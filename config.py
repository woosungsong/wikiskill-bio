"""실험 설정을 한 곳에서 관리합니다. 모델을 바꿀 때는 여기만 고치세요."""
import os

# ── LLM ─────────────────────────────────────────────
# 실제 사용 가능한 모델 이름은 Google AI Studio의 모델 목록에서 확인하세요.
# (논문: Gemini-3.5-Flash)
MODEL = os.getenv("WIKISKILL_MODEL", "gemini-3.5-flash-lite")
TEMPERATURE = 0.0
MAX_OUTPUT_TOKENS = 8192

# MOCK=1 이면 API를 부르지 않고 가짜 응답으로 파이프라인만 테스트합니다.
MOCK = os.getenv("WIKISKILL_MOCK", "0") == "1"

# ── 호출 제어 (429 대비) ─────────────────────────────
CONCURRENCY = int(os.getenv("WIKISKILL_CONCURRENCY", "4"))  # 동시 요청 수
MAX_RETRIES = 12                                             # 실패 시 재시도 횟수
RPM = int(os.getenv("WIKISKILL_RPM", "0"))  # 분당 최대 요청 수 (0이면 제한 없음). 무료 티어면 5~10

# ── WikiSkill 하이퍼파라미터 (논문 부록 C) ───────────
ITERATIONS = 8            # 진화 반복 횟수 (논문 Table 5: Iter 0~7)
SAMPLE_FAIL = 5           # Wiki Maintainer에게 줄 실패 trace 최대 개수
SAMPLE_PASS = 3           # 성공 trace 최대 개수
TRACE_CHAR_LIMIT = 15000  # trace 하나당 최대 글자 수
PROPOSER_MAX_TURNS = 20   # Skill Proposer ReAct 최대 턴 (논문: 10~20)
PROPOSER_MIN_TRACES = 4   # 제안 전에 최소로 읽어야 하는 trace 수
