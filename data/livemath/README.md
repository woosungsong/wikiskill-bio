# LiveMath 데이터 넣는 곳

`train.jsonl`, `val.jsonl`, `test.jsonl` 세 파일을 이 폴더에 넣으세요. 한 줄에 문제 하나씩입니다.

```json
{"id": "train_00", "input": "문제 본문\n(A) ...\n(B) ...\n(C) ...\n(D) ...", "answer": "B"}
```

- `id`: 분할 안에서 겹치지 않는 이름
- `input`: 문제와 보기 전체 (모델에게 그대로 전달됨)
- `answer`: 정답 보기 라벨 한 글자

논문 분할은 train 35 / val 18 / test 124이고, EvoSkill·SkillOpt와 동일한 분할을 썼다고 되어 있습니다.
가능하면 해당 논문들의 공개 저장소에서 분할을 가져오세요. 원본: LiveMathematicianBench (He et al., 2026, arXiv:2604.01754).
