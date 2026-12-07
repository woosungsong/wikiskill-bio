# WikiSkill 재현 및 무염색 세포 생존 판별 확장 (컴공 졸업프로젝트)

> 참고 논문: *WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution* (Google Research, arXiv:2608.27454, 2026)
> 1차 피드백: "기존 방법을 먼저 자기 환경에서 구현(벤치마킹)할 것" → WikiSkill 재현부터 진행

## 목표

1. **재현**: WikiSkill을 직접 구현하고 LiveMathematicianBench에서 No skill 대비 향상 확인
2. **검증·개선**: 향상의 원인 분석, 지름길(shortcut) 검증, 반례·노이즈에 강한 gating 개선
3. **최종 목표**: 현미경 명시야 이미지에서 세포를 하나하나 분리해 **염색 없이 생존/사멸 판별**
   - 연구 질문: 수학 문제에서 성능을 올린 WikiSkill 방식이 세포 생존 판별 성능도 올릴 수 있는가?

## 현재 진행 상황 (2026-10-17)

| 단계 | 상태 |
|---|---|
| WikiSkill 루프 구현 (raw / wiki / skills, Maintainer, Proposer, gating) | ✅ 완료 |
| LiveMath 데이터 변환 (보기 섞기 포함) | ✅ 완료 |
| No skill 기준 점수 | ✅ 완료 (29.0%) |
| WikiSkill 1차 실행 (v0) | ✅ 완료 (37.9%), 위키 누적 문제 발견 |
| Maintainer JSON 파싱/재시도 수정 후 재실행 (v1) | ✅ 완료 (seed 0: 43.5%) |
| seed 1, 2 반복 + paired bootstrap | ✅ 완료 (3회 평균 41.7%, p < 0.001) |
| 향상 원인 분석 (문제 유형별) | ✅ 완료 (catch-all 보기 유형에서만 향상) |
| catch-all 대조 실험 (지름길 검증) | ✅ 완료 (공정 세트 +8.9%p) |
| 반례·노이즈에 강한 gating 개선 | ⬜ 구현 예정 |
| 세포 생존 판별 파이프라인 (분할, 염색 기반 자동 라벨링) | ⬜ 예정 (10월 말 촬영) |
| VLM + WikiSkill 세포 생존 판별 실험 | ⬜ 예정 |

## 실험 설정

- 모델: `gemini-3.5-flash-lite` (무료 티어 제약. 논문은 Gemini-3.5-Flash 사용)
  - `gemini-3.8-flash`는 무료 티어 하루 요청 한도가 매우 낮아 사용 불가
- 데이터: LiveMathematicianBench **아카이브 세트(2025-11 \~ 2026-02, 177문제)** → train 35 / val 18 / test 124
  - 아카이브 문제 수가 논문 분할 합계(177)와 정확히 일치
  - 원본은 정답이 모두 (A)라서 보기를 섞고 라벨을 다시 붙임 (seed 0)
- 반복 8회, Maintainer 샘플은 실패 5 + 성공 3, trace당 15,000자 제한 (논문 부록 C와 동일)
- 독립 실행 3회(seed 0, 1, 2), 통계는 paired bootstrap (1,000회)

## 결과

### 1. 재현 결과 (test 124문제)

| 방법 | seed 0 | seed 1 | seed 2 | **평균** |
|---|---|---|---|---|
| 찍기 (보기 5개) | | | | 20.0% |
| No skill | | | | **29.0%** |
| WikiSkill v0 (위키 거의 누적 안 됨) | 37.9% | | | 37.9% |
| **WikiSkill v1** | 43.5% | 43.5% | 37.9% | **41.7%** |

- WikiSkill − No skill = **+12.6%p, paired bootstrap p < 0.001**
- 논문(Gemini-3.5-Flash): 33.0% → 72.6%. 우리는 더 작은 Flash-Lite라 향상 폭이 작음
- v0(37.9%) vs v1(43.5%): 위키가 제대로 누적될 때 향상이 더 큼 → 논문의 "위키가 중요하다" 주장과 일치 (seed 1개 기준)

채택된 스킬 (`runs/livemath_wikiskill_gemini-3.5-flash-lite_s*/skills/`)

| seed | 스킬 |
|---|---|
| 0 | `extremal_option_skepticism` |
| 1 | `math_multiple_choice_catch_all_verification` |
| 2 | `advanced_math_asymptotics_and_bounds` (Iteration 4 수정에서 catch-all 확인 항목 추가) |

### 2. 향상 원인 분석

"One of the remaining options is correct, but a stronger result can be proven." 보기(**catch-all**)가 있는 문제는 177문제 중 85개이고, **85개 모두 이 보기가 정답**이다.

| 방법 | catch-all 문제 (66) | 나머지 (58) | catch-all 선택 횟수 |
|---|---|---|---|
| No skill | 1.5% | 60.3% | 1 |
| seed 0 | 33.3% | 55.2% | 22 |
| seed 1 | 27.3% | 62.1% | 18 |
| seed 2 | 19.7% | 58.6% | 13 |

→ 향상분은 **전부 catch-all 문제**에서 나왔다. 모델이 원래 이 보기를 거의 고르지 않던 편향을 세 seed의 스킬 모두가 교정했다. 나머지 문제 정답률은 거의 그대로다.

### 3. catch-all 대조 실험 (`control_catchall.py`)

catch-all이 없는 test 58문제에서 오답 보기 하나를 catch-all 문장으로 바꿈 → 이번에는 catch-all이 **오답**.

| 설정 | 원래 정답률 | 대조 정답률 | 변화 | 가짜 catch-all 선택 | 판정 |
|---|---|---|---|---|---|
| No skill | 60.3% | 63.8% | +3.4%p | 0 / 58 | catch-all을 안 고름 |
| seed 0 | 55.2% | 43.1% | −12.1%p | 14 / 58 | **지름길** |
| seed 1 | 62.1% | 56.9% | −5.2%p | 9 / 58 | 일부 지름길 |
| seed 2 | 58.6% | 62.1% | +3.4%p | 2 / 58 | **실제로 구별** |

**공정 세트** (catch-all이 정답인 66문제 + 오답인 58문제 = 124문제)

| 방법 | 원래 test | 공정 세트 |
|---|---|---|
| No skill | 29.0% | 30.6% |
| seed 0 / 1 / 2 | 43.5 / 43.5 / 37.9% | 37.9 / 41.1 / 39.5% |
| **WikiSkill 평균** | 41.7% (+12.6%p) | **39.5% (+8.9%p)** |

→ 향상 일부는 벤치마크 규칙성(지름길) 덕분이지만, 이를 빼도 **+8.9%p의 실제 향상**이 남는다.

### 4. 발견한 한계

- **val 노이즈**: val이 18문제라 1문제 = 5.6%p. 스킬이 없는 같은 조건에서도 baseline val이 seed별로 0.500 / 0.444로 다름 (temperature 0이어도 출력이 완전히 같지 않음). seed 2 Iteration 5\~7에서 비슷한 수정안의 val이 0.444 → 0.611 → 0.389로 출렁임
- **지름길 미검출**: val에 catch-all이 오답인 문제가 없어서, 원래 gating은 지름길 스킬과 진짜 스킬을 구별하지 못함

→ 개선안: **반례가 섞인 val + 반복 평가로 gating**

## 구조

```
config.py            설정 (모델, 동시성, RPM, 하이퍼파라미터)
llm.py               Gemini 호출 (재시도, 요청 속도 제한, 응답 캐시로 이어하기, MOCK)
prepare_livemath.py  Hugging Face LiveMathematicianBench → data/livemath/*.jsonl
control_catchall.py  catch-all 대조 실험 (지름길 검증)
engine/              (담당 A) LLM 에이전트
  prompts.py         논문 부록 E 프롬프트
  agent.py           Inference Agent: 스킬만 보고 문제 풀기 (위키 접근 없음)
  maintainer.py      Wiki Maintainer: 실패/성공 trace 분석 → 위키 패치
  proposer.py        Skill Proposer: ReAct로 위키·trace를 읽고 스킬 수정안 1개
  patch.py           append / replace / insert_after
harness/             (담당 B) 실험 환경
  evaluate.py        데이터 로딩, 채점, 병렬 평가
  loop.py            진화 루프 + gating/rollback + skill-impact 기록 (이어하기 시 상태 초기화)
  stats.py           결과표 + paired bootstrap
run.py               실행 진입점
```

실행 결과(`runs/<data>_<method>_<model>_s<seed>/`):
`raw/`(풀이 기록) · `wiki/`(index, log, skill-impact, patterns) · `skills/`(채택된 스킬) · `candidates/` · `results.json`
대조 실험 결과: `runs/control_catchall/` (`results.json`, 설정별 `raw/`)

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
$env:WIKISKILL_MOCK="0"
python run.py --method noskill   --seed 0
python run.py --method wikiskill --seed 0     # seed 1, 2도 같은 방식
python control_catchall.py                     # 대조 실험

python -m harness.stats runs\livemath_noskill_gemini-3.5-flash-lite_s0 runs\livemath_wikiskill_gemini-3.5-flash-lite_s0 runs\livemath_wikiskill_gemini-3.5-flash-lite_s1 runs\livemath_wikiskill_gemini-3.5-flash-lite_s2
```

- API 호출 없이 흐름만 확인: `$env:WIKISKILL_MOCK="1"; python run.py --method wikiskill --data data/sample --iters 2 --seed 99`
- 하루 한도(약 500회)로 멈추면 같은 명령을 다시 실행하면 됨 (응답 캐시에서 이어짐). 한도는 한국 시간 오후 4시경 초기화.
- 같은 터미널이 아니면 환경 변수를 다시 설정해야 함

## 논문 구현과 다른 점

- Skill Proposer의 도구 호출을 function calling 대신 **매 턴 JSON 응답** 방식으로 구현
- Maintainer가 JSON 파싱에 실패하거나 패턴을 하나도 만들지 않으면 최대 2회 다시 요청 (작은 모델 대응)
- 모델: Gemini-3.5-Flash → Gemini-3.5-Flash-Lite

## 다음 계획

1. **반례·노이즈에 강한 gating** 구현 → 원래 gating과 비교 (공정 세트 정확도, 가짜 catch-all 선택률)
2. **세포 생존 판별 데이터** (10월 말 촬영)
   - HaCaT 2D 배양, IXplore 20×, 명시야 + Calcein-AM(생존) + PI(사멸) 동시 촬영
   - 조건: 대조군 / 사이토카인 저·고농도 / 양성 대조군, 시야 20\~30장, 시야 단위 분할
   - Cellpose 분할 → 마스크 안 형광 세기로 세포별 정답 자동 라벨링
3. **VLM + WikiSkill 세포 생존 판별**
   - 비교: VLM 단독 / VLM + WikiSkill(원래 gating) / VLM + WikiSkill(반례 gating) / CNN(적은·많은 데이터)
   - 세포 과제의 지름길 위험(둥근 분열 세포, 초점 어긋남, 웰 배경)을 반례 val로 방지
4. 로컬 GPU 서버(Qwen 계열 VLM, Cellpose, CNN)로 API 한도 문제 완화
