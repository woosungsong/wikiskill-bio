"""append / replace / insert_after 패치 연산 (위키 패턴과 스킬에서 공통 사용)."""


def apply_edits(text: str, edits: list[dict]) -> str:
    for e in edits or []:
        op, content = e.get("op"), e.get("content", "")
        target = e.get("target", "")
        if op == "append":
            text = text.rstrip("\n") + "\n" + content + "\n"
        elif op == "replace" and target and target in text:
            text = text.replace(target, content, 1)
        elif op == "insert_after" and target and target in text:
            i = text.index(target) + len(target)
            text = text[:i] + "\n" + content + text[i:]
        else:
            print(f"  [patch] 적용 실패 (target 없음): op={op}, target={target[:40]!r}")
    return text
