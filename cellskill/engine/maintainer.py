"""Wiki Maintainer (오답노트 AI): 샘플 trace를 분석해 위키를 패치 방식으로 갱신합니다."""
import random
from pathlib import Path

import config
import llm
from engine.agent import format_trace
from engine.patch import apply_edits
from engine.prompts import WIKI_MAINTAINER


def init_wiki(wiki: Path):
    (wiki / "patterns").mkdir(parents=True, exist_ok=True)
    for name, head in [("index.md", "# Pattern Index\n"), ("log.md", "# Evolution Log\n"),
                       ("skill-impact.md", "# Skill Impact Tracker\n")]:
        p = wiki / name
        if not p.exists():
            p.write_text(head, encoding="utf-8")


def sample_traces(traces: list[dict], rng: random.Random) -> list[dict]:
    fails = [t for t in traces if t["score"] < 1]
    passes = [t for t in traces if t["score"] >= 1]
    return (rng.sample(fails, min(config.SAMPLE_FAIL, len(fails)))
            + rng.sample(passes, min(config.SAMPLE_PASS, len(passes))))


def wiki_context(wiki: Path) -> str:
    parts = [f"=== wiki/{n} ===\n{(wiki / n).read_text(encoding='utf-8')}"
             for n in ("index.md", "log.md")]
    for p in sorted((wiki / "patterns").glob("*.md")):
        parts.append(f"=== wiki/patterns/{p.name} ===\n{p.read_text(encoding='utf-8')}")
    return "\n\n".join(parts)


def _safe_name(name: str) -> str:
    name = Path(name).name  # 경로 조작 방지
    return name if name.endswith(".md") else name + ".md"


async def maintain_wiki(wiki: Path, traces: list[dict], iteration: int, rng: random.Random):
    sample = sample_traces(traces, rng)
    user = (f"# Iteration {iteration}\n\n## Current wiki\n{wiki_context(wiki)}\n\n"
            f"## Sampled execution traces ({len(sample)})\n\n"
            + "\n\n".join(format_trace(t, config.TRACE_CHAR_LIMIT) for t in sample))
    messages = [{"role": "user", "text": user}]
    out = None
    for attempt in range(3):
        try:
            raw = await llm.generate(WIKI_MAINTAINER, messages, json_mode=True)
        except llm.BadRequest as e:
            print(f"  [maintainer] 입력이 너무 김 → 이번 반복 wiki 갱신 생략 ({str(e)[:80]})")
            break
        try:
            out = llm.parse_json(raw)
            if not isinstance(out, dict):
                raise ValueError("JSON object가 아님")
        except Exception as e:
            print(f"  [maintainer] JSON 파싱 실패 ({attempt + 1}/3): {e}")
            with open(wiki.parent / "maintainer_errors.log", "a", encoding="utf-8") as f:
                f.write(f"\n===== iter {iteration} attempt {attempt + 1}: {e}\n{raw}\n")
            messages += [{"role": "model", "text": raw},
                         {"role": "user", "text": "Your output was not ONE valid JSON object. "
                                                  "Return exactly one JSON object and nothing else."}]
            out = None
            continue
        if not (out.get("create_patterns") or out.get("update_patterns")) and attempt < 2:
            # 실패 trace가 있는데 위키를 하나도 안 바꾸면 위키가 쌓이지 않으므로 한 번 더 요청
            print("  [maintainer] 패턴 변경 없음 → 다시 요청")
            messages += [{"role": "model", "text": raw},
                         {"role": "user", "text": "You made no pattern changes, but there are failing "
                          "traces. Create at least one new pattern or update an existing pattern "
                          "with new evidence (task ids, root cause, fix). Return the full JSON again."}]
            continue
        break
    if out is None:
        return

    # 작은 모델이 형식을 어기는 경우(목록 대신 문자열 등)는 그 항목만 건너뜀
    creates = [p for p in (out.get("create_patterns") or []) if isinstance(p, dict) and p.get("name")]
    updates = [p for p in (out.get("update_patterns") or []) if isinstance(p, dict) and p.get("name")]
    for p in creates:
        (wiki / "patterns" / _safe_name(p["name"])).write_text(str(p.get("content", "")), encoding="utf-8")
    for p in updates:
        path = wiki / "patterns" / _safe_name(p["name"])
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        edits = [e for e in (p.get("edits") or []) if isinstance(e, dict)]
        path.write_text(apply_edits(old, edits), encoding="utf-8")
    if isinstance(out.get("update_index"), str) and out.get("update_index"):
        (wiki / "index.md").write_text("# Pattern Index\n" + out["update_index"].strip() + "\n",
                                       encoding="utf-8")
    with open(wiki / "log.md", "a", encoding="utf-8") as f:
        f.write(f"\n## Iteration {iteration}\n{out.get('append_log', '')}\n")
    print(f"  [maintainer] 패턴 생성 {len(creates)}, 수정 {len(updates)}")