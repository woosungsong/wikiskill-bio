"""Gemini 호출 래퍼: 재시도(429/5xx), 토큰 사용량 집계, MOCK 모드, 이미지 입력.

messages 항목에 "image": 파일경로 를 넣으면 텍스트와 함께 이미지를 보낸다 (세포 판별용)."""
import asyncio
import hashlib
import json
import random
import re
from collections import Counter
from pathlib import Path

import config

USAGE = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "cache_hits": 0}
CACHE_DIR: Path | None = None   # run.py가 run 폴더 안으로 지정 → 중단 후 재실행 시 이어하기
_occ = Counter()
_client = None
_sem = None
_rate_lock = None
_last_call = 0.0


async def _throttle():
    """config.RPM이 설정되면 요청 사이 간격을 60/RPM초 이상으로 유지."""
    global _rate_lock, _last_call
    if config.RPM <= 0:
        return
    if _rate_lock is None:
        _rate_lock = asyncio.Lock()
    async with _rate_lock:
        loop = asyncio.get_running_loop()
        wait = _last_call + 60.0 / config.RPM - loop.time()
        if wait > 0:
            await asyncio.sleep(wait)
        _last_call = loop.time()


def _get_client():
    global _client
    if _client is None:
        from google import genai  # pip install google-genai
        _client = genai.Client()  # 환경 변수 GEMINI_API_KEY (또는 GOOGLE_API_KEY) 사용
    return _client


def _sema():
    global _sem
    if _sem is None:
        _sem = asyncio.Semaphore(config.CONCURRENCY)
    return _sem


MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".tif": "image/tiff", ".tiff": "image/tiff"}


def _image_bytes(path, contrast: bool):
    p = Path(path)
    if not contrast:
        return p.read_bytes(), MIME.get(p.suffix.lower(), "image/png")
    import io
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(p).convert("L"), dtype=np.float64)
    lo, hi = np.percentile(a, 1), np.percentile(a, 99)
    a = np.clip((a - lo) / (hi - lo + 1e-9), 0, 1) * 255
    buf = io.BytesIO()
    Image.fromarray(a.astype(np.uint8)).save(buf, format="PNG")
    return buf.getvalue(), "image/png"


def _parts(m: dict, types):
    """m["items"] = [{"text": ...} | {"image": 경로, "contrast": bool}, ...] 순서대로. 없으면 text + image."""
    items = m.get("items") or ([{"text": m["text"]}] + ([{"image": m["image"]}] if m.get("image") else []))
    parts = []
    for it in items:
        if "text" in it:
            parts.append(types.Part(text=it["text"]))
        else:
            data, mime = _image_bytes(it["image"], it.get("contrast", False))
            parts.append(types.Part.from_bytes(data=data, mime_type=mime))
    return parts


# ── 로컬 백엔드: llama-server(OpenAI 호환 /v1/chat/completions) ──────
def _local_content(m: dict):
    items = m.get("items") or ([{"text": m["text"]}] + ([{"image": m["image"]}] if m.get("image") else []))
    if all("text" in it for it in items):
        return "\n".join(it["text"] for it in items)
    out = []
    for it in items:
        if "text" in it:
            out.append({"type": "text", "text": it["text"]})
        else:
            import base64
            data, mime = _image_bytes(it["image"], it.get("contrast", False))
            out.append({"type": "image_url", "image_url": {
                "url": f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"}})
    return out


class BadRequest(Exception):
    """로컬 서버 400 (주로 입력이 context 한도 초과). 재시도하지 않는다."""


def _local_call(system: str, messages: list[dict], json_mode: bool, schema=None) -> tuple[str, dict]:
    import urllib.request
    msgs = ([{"role": "system", "content": system}] if system else []) + [
        {"role": "assistant" if m["role"] == "model" else "user", "content": _local_content(m)}
        for m in messages]
    body = {"model": config.LOCAL_MODEL, "messages": msgs, "temperature": config.TEMPERATURE,
            "max_tokens": config.MAX_OUTPUT_TOKENS, "reasoning_effort": "none",   # base.py와 동일
            "chat_template_kwargs": {"enable_thinking": False}}
    if schema:      # base.py와 같은 강제 스키마: 키 이름·형식이 어긋날 수 없음
        body["response_format"] = {"type": "json_schema", "json_schema": {
            "name": "cell_classification", "strict": True, "schema": schema}}
    elif json_mode:
        body["response_format"] = {"type": "json_object"}
    req = urllib.request.Request(config.LOCAL_URL, data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    import urllib.error
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            res = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        if e.code == 400:   # 보통 context 초과 → 같은 요청 재시도는 무의미
            raise BadRequest(detail) from None
        raise
    return (res["choices"][0].get("message", {}).get("content") or ""), (res.get("usage") or {})


async def generate(system: str, messages: list[dict], json_mode: bool = False, schema=None) -> str:
    """messages: [{"role": "user" | "model", "text": "...", "image": 경로(선택)}] → 모델 응답 텍스트"""
    if config.MOCK:
        return _mock(system, messages)

    if config.BACKEND != "local":
        from google.genai import types

    # ── 캐시: 같은 run 안에서 이미 받은 응답은 다시 호출하지 않음 (한도 초과로 끊겨도 이어하기) ──
    base = hashlib.sha256(json.dumps([config.LOCAL_MODEL if config.BACKEND == "local" else config.MODEL, system, messages, json_mode] + ([schema] if schema else []),
                                     ensure_ascii=False).encode()).hexdigest()[:32]
    _occ[base] += 1                       # 같은 프롬프트의 n번째 호출은 별도 응답으로 취급
    cache_file = CACHE_DIR / base[:2] / f"{base}_{_occ[base]}.json" if CACHE_DIR else None
    if cache_file and cache_file.exists():
        USAGE["cache_hits"] += 1
        return json.loads(cache_file.read_text(encoding="utf-8"))["text"]

    if config.BACKEND == "local":
        async with _sema():
            for attempt in range(config.MAX_RETRIES):
                try:
                    text, u = await asyncio.to_thread(_local_call, system, messages, json_mode, schema)
                    break
                except BadRequest:
                    raise
                except Exception as e:
                    if attempt == config.MAX_RETRIES - 1:
                        raise
                    print(f"  [llm-local] {e!r}, 5초 후 재시도 ({attempt + 1})")
                    await asyncio.sleep(5)
        USAGE["calls"] += 1
        USAGE["input_tokens"] += u.get("prompt_tokens", 0)
        USAGE["output_tokens"] += u.get("completion_tokens", 0)
        if cache_file:
            cache_file.parent.mkdir(parents=True, exist_ok=True)
            cache_file.write_text(json.dumps({"text": text}, ensure_ascii=False), encoding="utf-8")
        return text

    contents = [types.Content(role=m["role"], parts=_parts(m, types)) for m in messages]
    cfg = types.GenerateContentConfig(
        system_instruction=system or None,     # 스킬이 없으면 시스템 프롬프트 없음 (baseline과 동일)
        temperature=config.TEMPERATURE,
        max_output_tokens=config.MAX_OUTPUT_TOKENS,
        response_mime_type="application/json" if json_mode else "text/plain",
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )

    async with _sema():
        for attempt in range(config.MAX_RETRIES):
            try:
                await _throttle()
                resp = await _get_client().aio.models.generate_content(
                    model=config.MODEL, contents=contents, config=cfg)
                u = resp.usage_metadata
                USAGE["calls"] += 1
                USAGE["input_tokens"] += (u.prompt_token_count or 0) if u else 0
                USAGE["output_tokens"] += (u.candidates_token_count or 0) if u else 0
                text = resp.text or ""
                if cache_file:
                    cache_file.parent.mkdir(parents=True, exist_ok=True)
                    cache_file.write_text(json.dumps({"text": text}, ensure_ascii=False),
                                          encoding="utf-8")
                return text
            except Exception as e:  # 429(한도 초과), 503(과부하) 등은 기다렸다가 재시도
                code = getattr(e, "code", None)
                if code not in (429, 500, 503, 504) or attempt == config.MAX_RETRIES - 1:
                    raise
                wait = min(60, 2 ** attempt) + random.random()
                print(f"  [llm] {code} 에러, {wait:.1f}초 후 재시도 ({attempt + 1})")
                await asyncio.sleep(wait)
    return ""


def parse_json(text: str) -> dict:
    """모델이 ```json``` 으로 감싸거나, JSON 뒤에 다른 글/두 번째 객체를 붙여도 첫 객체만 파싱."""
    text = text.strip()
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if m:
        text = m.group(1).strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start = text.find("{")
        if start < 0:
            raise
        obj, _ = json.JSONDecoder().raw_decode(text[start:])  # 첫 번째 완결된 객체까지만
        return obj


# ── MOCK: API 없이 전체 흐름을 테스트하기 위한 가짜 응답 ──────────────
def _mock(system: str, messages: list[dict]) -> str:
    USAGE["calls"] += 1
    if "Wiki Maintainer" in system:
        return json.dumps({
            "create_patterns": [{"name": "mock-pattern.md",
                                 "content": "# mock-pattern\n설명: 테스트용 패턴\n"}],
            "update_patterns": [],
            "update_index": "- [mock-pattern](wiki/patterns/mock-pattern.md): 테스트용",
            "append_log": "mock iteration",
        })
    if "Skill Proposer" in system:
        n_model_turns = sum(1 for m in messages if m["role"] == "model")
        reads = ["wiki/index.md", "wiki/skill-impact.md"] + [f"traces/{i}" for i in range(4)]
        if n_model_turns < len(reads):
            path = reads[n_model_turns]
            if path.startswith("traces/"):  # 실제 존재하는 trace 이름을 첫 메시지에서 찾아 사용
                ids = re.findall(r"^- (\S+): (?:PASS|FAIL)", messages[0]["text"], re.M)
                path = f"traces/{ids[n_model_turns - 2]}" if len(ids) > n_model_turns - 2 else path
            return json.dumps({"thought": "읽어보자", "tool": "read_file", "args": {"path": path}})
        k = random.randint(0, 999)
        return json.dumps({"thought": "제안", "tool": "finish", "args": {"proposal": {
            "action": "create", "name": f"mock_skill_{k}",
            "skill_md": f"---\nname: mock_skill_{k}\ndescription: test\n---\n- 보기를 하나씩 검증할 것",
            "purpose_md": "Origin: mock"}}})
    return json.dumps({"result": random.choice([0, 1]),
                       "observation": ["mock a", "mock b", "mock c"],
                       "description": ["mock x", "mock y", "mock z"]})