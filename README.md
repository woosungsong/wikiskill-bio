# WikiSkill 재현 및 바이오 확장 (컴공 졸업프로젝트)

> 참고 논문: *WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution* (Google Research, arXiv:2608.27454, 2026)
> 1차 피드백: "기존 방법을 먼저 자기 환경에서 구현(벤치마킹)할 것" → WikiSkill 재현부터 진행

## 목표

1. **재현**: WikiSkill을 직접 구현하고 LiveMathematicianBench에서 No skill 대비 향상 확인
2. **개선**: 작은 val 세트에서 생기는 gating 노이즈 문제 개선 (반복 평가 기반 gating)
3. **확장**: 바이오 태스크(사이토카인/약물 조합 독성 예측, 세포 생사 판별)로 적용

## 현재 진행 상황 (2026-10)

| 단계 | 상태 |
|---|---|
| WikiSkill 루프 구현 (raw / wiki / skills, Maintainer, Proposer, gating) | ✅ 완료 |
| LiveMath 데이터 변환 (보기 섞기 포함) | ✅ 완료 |
| No skill 기준 점수 | ✅ 완료 |
| WikiSkill 1차 실행 (v0) | ✅ 완료, 위키 누적 문제 발견 |
| Maintainer JSON 파싱/재시도 수정 후 재실행 (v1) | ⏳ 진행 중 |
| seed 1, 2 반복 + paired bootstrap | ⬜ 예정 |
| 노이즈에 강한 gating 개선 | ⬜ 예정 |
| 바이오 태스크 적용 | ⬜ 예정 |

### 실험 설정

- 모델: `gemini-3.5-flash-lite` (무료 티어 제약. 논문은 Gemini-3.5-Flash 사용)
  - `gemini-3.8-flash`는 무료 티어 하루 요청 한도가 매우 낮아 사용 불가
- 데이터: LiveMathematicianBench 2025-11 ~ 2026-02 (177문제) → train 35 / val 18 / test 124
  - 이 4개월치 문제 수가 논문 분할 합계(177)와 정확히 일치해서 선택 (논문에 명시된 것은 아님)
  - 원본은 정답이 모두 (A)라서 보기를 섞고 라벨을 다시 붙임 (seed 0)
- 반복 8회, Maintainer 샘플은 실패 5 + 성공 3, trace당 15,000자 제한 (논문 부록 C와 동일)

### 결과 (seed 0)

| 방법 | test 정확도 (124문제) | 비고 |
|---|---|---|
| 찍기 | 20.0% | 보기 5개 |
| No skill | **29.0%** | 논문 Gemini-3.5-Flash: 33.0% |
| WikiSkill v0 | **37.9%** (+8.9%p) | val 50.0% → 66.7%, 스킬 1개 채택, LLM 호출 553회, 약 56분 |

**v0의 한계**: Wiki Maintainer가 JSON 파싱에 실패하거나 패턴을 만들지 않아 **위키가 거의 쌓이지 않았음**. Proposer도 8회 중 5회 `no_action`. 그래서 v0는 위키 없이 스킬만 진화한 경우에 가깝다. v1에서 파싱을 보강하고 재시도를 추가함.

**관찰**: val이 18문제라 50.0% → 66.7%는 3문제 차이. gating 판단이 노이즈에 크게 흔들림 → 개선 목표 2의 근거.

## 구조

```
config.py            설정 (모델, 동시성, RPM, 하이퍼파라미터)
llm.py               Gemini 호출 (재시도, 요청 속도 제한, 응답 캐시로 이어하기, MOCK)
prepare_livemath.py  Hugging Face LiveMathematicianBench → data/livemath/*.jsonl
engine/              (담당 A) LLM 에이전트
  prompts.py         논문 부록 E 프롬프트
  agent.py           Inference Agent: 스킬만 보고 문제 풀기 (위키 접근 없음)
  maintainer.py      Wiki Maintainer: 실패/성공 trace 분석 → 위키 패치
  proposer.py        Skill Proposer: ReAct로 위키·trace를 읽고 스킬 수정안 1개
  patch.py           append / replace / insert_after
harness/             (담당 B) 실험 환경
  evaluate.py        데이터 로딩, 채점, 병렬 평가
  loop.py            진화 루프 + gating/rollback + skill-impact 기록
  stats.py           결과표 + paired bootstrap
run.py               실행 진입점
```

실행 결과(`runs/<data>_<method>_<model>_s<seed>/`):
`raw/`(풀이 기록) · `wiki/`(index, log, skill-impact, patterns) · `skills/`(채택된 스킬) · `candidates/` · `results.json`

## 실행 방법

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
$env:GEMINI_API_KEY="..."          # 키는 절대 커밋하지 말 것

python prepare_livemath.py          # 데이터 생성

$env:PYTHONUTF8="1"
$env:WIKISKILL_CONCURRENCY="1"     # 무료 티어
$env:WIKISKILL_RPM="10"
python run.py --method noskill   --seed 0
python run.py --method wikiskill --seed 0
python -m harness.stats (Get-ChildItem runs\livemath_*).FullName
```

- API 호출 없이 흐름만 확인: `$env:WIKISKILL_MOCK="1"; python run.py --method wikiskill --data data/sample --iters 2`
- 하루 한도로 멈추면 같은 명령을 다시 실행하면 됨 (응답 캐시에서 이어짐). 한도는 한국 시간 오후 4시경 초기화.

## 논문 구현과 다른 점

- Skill Proposer의 도구 호출을 function calling 대신 **매 턴 JSON 응답** 방식으로 구현
- Maintainer가 패턴을 하나도 만들지 않으면 최대 2회 다시 요청 (작은 모델 대응)
- 모델: Gemini-3.5-Flash → Gemini-3.5-Flash-Lite

## 다음 계획

1. v1 재실행 → 위키 누적 확인 → seed 1, 2 → No skill 대비 bootstrap 유의성
2. 반복 평가 기반 gating 구현 및 비교
3. 바이오 태스크
   - 사이토카인 조합(IL-6, IL-8, TNF-α) 처리 후 생존율 구간 예측 (객관식)
   - (확장) IXplore 명시야 이미지 + Calcein/PI 염색으로 세포별 정답 자동 라벨링 → VLM + WikiSkill로 염색 없는 생사 판별
