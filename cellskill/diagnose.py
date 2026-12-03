"""VLM 진단: 입력 방식만 바꿔 가며 val에서 VLM 단독 성능 비교 → WikiSkill 본 실험 입력 방식 결정.

  python cellskill/diagnose.py --data cellskill/data/jimt1_full
조건: 그대로 / 대비 조정 / 예시 2장씩 / 대비 조정 + 예시 2장씩  (각 val 100개)
판단: 모두 균형 정확도 50% 근처면 "VLM이 차이를 못 본다" → WikiSkill 대신 형태 수치 조건으로.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

VARIANTS = [("그대로", {"CELL_CONTRAST": "0", "CELL_FEWSHOT": "0"}),
            ("대비 조정", {"CELL_CONTRAST": "1", "CELL_FEWSHOT": "0"}),
            ("예시 2장씩", {"CELL_CONTRAST": "0", "CELL_FEWSHOT": "2"}),
            ("대비 조정 + 예시 2장씩", {"CELL_CONTRAST": "1", "CELL_FEWSHOT": "2"})]

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--split", default="val")
    ap.add_argument("--out", default="cellskill/runs")
    a = ap.parse_args()
    here = Path(__file__).resolve().parent
    rows = []
    for name, env in VARIANTS:
        print(f"\n=== {name} ===", flush=True)
        e = {**os.environ, **env}
        subprocess.run([sys.executable, str(here / "run_cell.py"), "--data", a.data, "--method", "noskill",
                        "--split", a.split, "--out", a.out], env=e, check=False)
        inp = ("_c" if env["CELL_CONTRAST"] == "1" else "") + (f"_fs{env['CELL_FEWSHOT']}" if env["CELL_FEWSHOT"] != "0" else "")
        hits = sorted(Path(a.out).glob(f"{Path(a.data).name}_noskill{inp}_{a.split}_*_s0/results.json"))
        if hits:
            rows.append((name, json.loads(hits[-1].read_text(encoding="utf-8"))["test"]))
    print(f"\n{'조건':<22}{'균형정확도':>10}{'정확도':>8}{'사멸재현율':>10}{'생존재현율':>10}{'생존답비율':>10}")
    for name, m in rows:
        print(f"{name:<22}{m['balanced_accuracy']:>10.3f}{m['accuracy']:>8.3f}{m['recall_dead']:>10.3f}"
              f"{m['recall_alive']:>10.3f}{m['pred_alive_rate']:>10.3f}")
