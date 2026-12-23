# Experiment data

`draw.py` reads the three JSON files for the planner comparisons and the sampling sweep. The crosswalk example in `crosswalk.npz` is a separate illustration.

The driving augmentation column uses two more files, exported from the benchmark in cy-cheng/dma (docs/08, `results/bench/`):

- `aug_benchmark.json`: TS minus each of the 10 other methods at matched caution on test set t1 (`test_t1_TS1_primary_k10.json`), and the default-margin collision rates (`summary_t1_m03.json`).
- `aug_examples.npz`: three training windows (real, TS alpha 1 and alpha 0 for the same history; 8 history and 12 future points at 0.4 s) and the Argoverse 2 drivable areas and lane boundaries around them, all in the agent frame at t0. Polylines are separated by NaN rows.
