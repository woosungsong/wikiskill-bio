# 무염색 세포 생존 판별을 위한 스킬 진화 에이전트

건국대학교 컴퓨터공학과 졸업프로젝트 (2026-2)

텍스트 규칙(SKILL.md)만 반복해서 고쳐 LLM/VLM의 성능을 올리는 **WikiSkill**(Tang et al., 2026)을 직접 구현해 재현하고,
재현에서 발견한 **지름길(shortcut) 문제를 막는 반례 gating**을 제안·검증한 뒤,
이를 **염색 없는 명시야 세포 이미지의 생존/사멸 판별**에 적용했습니다.

> 참고 논문: L. Tang et al., *WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution*, arXiv:2608.27454, 2026

---

## 핵심 결과 요약

| 실험 | 결과 |
|---|---|
| WikiSkill 재현 (LiveMath, test 124) | No skill 29.0% → WikiSkill 41.7% (+12.6%p, p < 0.001, 3회 평균) |
| 향상 원인 분석 | 향상은 항상 정답인 catch-all 보기가 있는 문제에서만 발생. 일부 seed의 스킬은 catch-all을 고르도록 유도 (지름길) |
| 반례 gating (catch-all이 오답인 반례 val 14문제 추가) | 오답 catch-all 선택 8.3개 → 0\~0.7개로 지름길 차단. 대신 test 정확도도 29.6\~30.9%로 스킬 없음 수준 |
| 세포 데이터 구축 | HaCaT 10× 명시야 2장 → Cellpose 분할 → 세포 344개 수동 라벨 (사용 322개: 생존 251 / 사멸 71) |
| 세포 생존 판별 (3-fold 교차검증, test 322개 합산) | VLM 단독 64.2% / WikiSkill 64.0 ± 2.3% / 세포용 거부권 gating 64.1 ± 2.9% (balanced accuracy). **차이 없음** |
| gating 분석 | val 향상 평균 +7.9%p가 test에서는 −0.3%p → 작은 val로 고른 스킬이 test로 일반화되지 않음 |
| 사진 간 일반화 (B2로 학습 → live10 test, 48개) | 단독 30.7%, WikiSkill 45.4% → 처음 보는 사진에는 일반화되지 않음 |

결론: **작은 val로 스킬을 고르는 gating은 지름길과 우연에 취약**하다. 반례 gating은 지름길 스킬을 걸러내지만,
그 자체로 성능을 올리지는 않는다. 현재 설정(Qwen3.5-4B, 세포 322개)에서 WikiSkill의 세포 판별 향상은 확인되지 않았다.

| | |
|---|---|
| ![](figures/G7_gating_catchall_picks.png) | ![](figures/G14_hacat_cv_results.png) |
| 반례 gating: catch-all 선택률 | 세포 교차검증 결과 |
| ![](figures/G11_hacat_dataset.png) | ![](figures/G15_val_vs_test_gain.png) |
| 세포 데이터 구축 과정 | val 향상 vs test 향상 |

---

## 저장소 구조

```
.
├─ run.py, config.py, llm.py          LiveMath용 WikiSkill 실행 (Gemini)
├─ engine/, harness/                  WikiSkill 루프 (Inference / Wiki Maintainer / Skill Proposer / Gating)
├─ prepare_livemath.py                LiveMath 데이터 변환 (보기 섞기)
├─ control_catchall.py                catch-all 대조 실험 (오답 보기를 catch-all 문장으로 교체)
├─ make_cf_val.py                     반례 val 생성 (catch-all이 오답인 val 14문제)
├─ compare_gating.py                  gating 방식 비교 분석
├─ cellskill/                         세포 생존 판별용 WikiSkill (로컬 Qwen / Gemini)
│   ├─ run_cell.py                    VLM 단독(noskill) / WikiSkill 실행
│   ├─ harness/loop.py                gating (원래 / CELL_GATING=veto 세포용 거부권)
│   ├─ make_hacat_cv.py               3-fold 교차검증 + B2→live10 분할
│   ├─ baselines.py                   밝기·질감 수치 + 로지스틱 회귀 기준선
│   └─ run_cv.bat                     교차검증 실험 32회 일괄 실행 (Windows)
├─ manual/
│   ├─ segment_cells.py               Cellpose 분할 → 세포 이미지 (crops/context)
│   ├─ label_cells.py                 키보드 수동 라벨링 도구 (무작위 순서, Cohen's kappa 계산)
│   ├─ images/                        원본 10× 명시야 TIFF (B2, live10)
│   └─ cells/                         분할 결과, 세포 이미지, 라벨 (labels_song.csv)
├─ data/hacat_cv/                     교차검증 분할 (fold0~2, b2_to_live10)
├─ demo/app.py                        웹 데모 (Gradio)
├─ results/hacat/                     세포 실험 결과 (results.json, 채택된 SKILL.md, 스킬 이력)
├─ runs/                              LiveMath 실험 결과 (스킬, 위키, 결과)
├─ figures/                           그래프 (G1~G15)와 그리는 코드
└─ docs/                              최종 발표 자료, 데모·저장소 스크린샷
```

---

## 실행 방법

### 1. LiveMath 재현과 반례 gating (Gemini API)

```bash
pip install -r requirements.txt
export GEMINI_API_KEY=...                       # Windows: set GEMINI_API_KEY=...
python prepare_livemath.py                      # data/livemath 생성
python run.py --method noskill --seed 0
python run.py --method wikiskill --seed 0                     # 원래 gating
python make_cf_val.py                                         # 반례 val 생성
python run.py --method wikiskill --gating cf   --seed 0       # 반례 점수 gating
python run.py --method wikiskill --gating veto --seed 0       # 거부권 gating
python control_catchall.py                                    # catch-all 대조 실험
```

### 2. 세포 데이터 구축

```bash
python manual/segment_cells.py --src manual/images --out manual/cells --diameter 60
python manual/label_cells.py --cells manual/cells --name song          # 1=생존, 0=사멸, x=애매
python manual/label_cells.py --cells manual/cells --agree song friend   # 두 라벨러 일치도 (kappa)
python cellskill/make_hacat_cv.py --cells manual/cells --labels manual/cells/labels_song.csv --out data/hacat_cv
```

### 3. 세포 실험 (로컬 Qwen3.5-4B, 비용 0)

```bash
# llama.cpp 서버 (GPU 8GB에서 확인)
llama-server -hf SoAIHQ/Qwen3.5-4B-GGUF:Q4_K_M --port 9931 -c 32768 -np 1 -ngl 99

# 다른 창에서
set WIKISKILL_BACKEND=local
set CELL_CONTRAST=1
set CELL_FEWSHOT=1
python cellskill/run_cell.py --data data/hacat_cv/fold0 --method noskill   --seed 0 --out runs/hacat_cv
python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 0 --out runs/hacat_cv
set CELL_GATING=veto
python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 0 --out runs/hacat_cv
# 전체 32회: cellskill\run_cv.bat
```

### 4. 데모

```bash
pip install gradio cellpose tifffile
set WIKISKILL_BACKEND=local          # llama-server가 켜져 있어야 함
python demo/app.py                   # → http://127.0.0.1:7860
```

명시야 사진을 올리면 Cellpose로 세포를 분할하고, 세포마다 Qwen3.5-4B(+선택한 SKILL.md)가 생존/사멸과 판단 근거를 내고,
생존율과 함께 사진 위에 표시합니다. 원격 GPU PC에서 실행할 때는 `ssh -L 7860:127.0.0.1:7860 user@<GPU PC>`로 연결해 노트북 브라우저에서 엽니다.

*예시: B2 사진, 전체 312개 중 150개 판정 → 생존율 66.0% (생존 99, 사멸 51). 파란 테두리 = 생존, 주황 = 사멸*

![데모 실행 화면](docs/demo_screenshot.png)

![세포별 판정 근거 표](docs/demo_result_table.png)

---

## 한계

- 정답 라벨은 염색 기반이 아니라 연구자 1인이 명시야 사진을 보고 판정한 라벨임 (형광 시약 없음, 트리판블루는 흑백 카메라로 구분 불가)
- 사진 2장(B2, live10)뿐이라 교차검증은 세포 단위 분할. 사진 단위 일반화는 실패 (B2→live10)
- Qwen3.5-4B Q4 양자화, 출력 2,048토큰 제한으로 Wiki Maintainer JSON이 자주 잘리고 일부 반복을 건너뜀
- LiveMath는 비용 문제로 논문보다 작은 Gemini-3.5-Flash-Lite 사용

## 향후 계획

- 여러 웰 추가 촬영으로 세포 약 800개, 사진 단위 분할
- 2인 라벨링 후 Cohen's kappa, 일부는 염색으로 교차 확인
- val 확대와 세포용 반례 val 고도화, 더 큰 VLM 비교, 밝기·질감 수치를 VLM 입력에 함께 제공

이전 README(LiveMath 단계 상세 기록)는 [docs/README_livemath_old.md](docs/README_livemath_old.md)에 있습니다.
