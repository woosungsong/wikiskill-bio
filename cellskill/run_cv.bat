@echo off
rem cross-validation runs (re-run to resume from cache)
cd /d %~dp0..
set WIKISKILL_BACKEND=local
set WIKISKILL_MODEL=qwen35-4b
set WIKISKILL_CONCURRENCY=1
set PYTHONIOENCODING=utf-8
set CELL_CONTRAST=1
set CELL_FEWSHOT=1
set OUT=runs\hacat_cv

rem 1) VLM only, 3 runs per fold
if not exist %OUT%\fold0_noskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method noskill --seed 0 --out %OUT%
if not exist %OUT%\fold0_noskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method noskill --seed 1 --out %OUT%
if not exist %OUT%\fold0_noskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method noskill --seed 2 --out %OUT%
if not exist %OUT%\fold1_noskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method noskill --seed 0 --out %OUT%
if not exist %OUT%\fold1_noskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method noskill --seed 1 --out %OUT%
if not exist %OUT%\fold1_noskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method noskill --seed 2 --out %OUT%
if not exist %OUT%\fold2_noskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method noskill --seed 0 --out %OUT%
if not exist %OUT%\fold2_noskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method noskill --seed 1 --out %OUT%
if not exist %OUT%\fold2_noskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method noskill --seed 2 --out %OUT%
if not exist %OUT%\b2_to_live10_noskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/b2_to_live10 --method noskill --seed 0 --out %OUT%
if not exist %OUT%\b2_to_live10_noskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/b2_to_live10 --method noskill --seed 1 --out %OUT%
if not exist %OUT%\b2_to_live10_noskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/b2_to_live10 --method noskill --seed 2 --out %OUT%

rem 2) WikiSkill orig / veto gating, seed 0 first
set CELL_GATING=orig
if not exist %OUT%\fold0_wikiskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold0_wikiskill_c_fs1_veto_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold1_wikiskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold1_wikiskill_c_fs1_veto_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold2_wikiskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold2_wikiskill_c_fs1_veto_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\b2_to_live10_wikiskill_c_fs1_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/b2_to_live10 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\b2_to_live10_wikiskill_c_fs1_veto_qwen35-4b_s0\results.json python cellskill/run_cell.py --data data/hacat_cv/b2_to_live10 --method wikiskill --seed 0 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold0_wikiskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 1 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold0_wikiskill_c_fs1_veto_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 1 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold1_wikiskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method wikiskill --seed 1 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold1_wikiskill_c_fs1_veto_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method wikiskill --seed 1 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold2_wikiskill_c_fs1_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method wikiskill --seed 1 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold2_wikiskill_c_fs1_veto_qwen35-4b_s1\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method wikiskill --seed 1 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold0_wikiskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 2 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold0_wikiskill_c_fs1_veto_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold0 --method wikiskill --seed 2 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold1_wikiskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method wikiskill --seed 2 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold1_wikiskill_c_fs1_veto_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold1 --method wikiskill --seed 2 --out %OUT%
set CELL_GATING=orig
if not exist %OUT%\fold2_wikiskill_c_fs1_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method wikiskill --seed 2 --out %OUT%
set CELL_GATING=veto
if not exist %OUT%\fold2_wikiskill_c_fs1_veto_qwen35-4b_s2\results.json python cellskill/run_cell.py --data data/hacat_cv/fold2 --method wikiskill --seed 2 --out %OUT%

echo ALL DONE
