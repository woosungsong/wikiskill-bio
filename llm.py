"""Gemini 호출 래퍼: 재시도(429/5xx), 토큰 사용량 집계, MOCK 모드."""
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


async def generate(system: str, messages: list[dict], json_mode: bool = False) -> str:
    """messages: [{"role": "user" | "model", "text": "..."}] → 모델 응답 텍스트"""
    if config.MOCK:
        return _mock(system, messages)

    from google.genai import types

    # ── 캐시: 같은 run 안에서 이미 받은 응답은 다시 호출하지 않음 (한도 초과로 끊겨도 이어하기) ──
    base = hashlib.sha256(json.dumps([config.MODEL, system, messages, json_mode],
                                     ensure_ascii=False).encode()).hexdigest()[:32]
    _occ[base] += 1                       # 같은 프롬프트의 n번째 호출은 별도 응답으로 취급
    cache_file = CACHE_DIR / base[:2] / f"{base}_{_occ[base]}.json" if CACHE_DIR else None
    if cache_file and cache_file.exists():
        USAGE["cache_hits"] += 1
        return json.loads(cache_file.read_text(encoding="utf-8"))["text"]

    contents = [{"role": m["role"], "parts": [{"text": m["text"]}]} for m in messages]
    cfg = types.GenerateContentConfig(
        system_instruction=system,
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
    return f"생각 중...\n<answer>{random.choice('ABCD')}</answer>"