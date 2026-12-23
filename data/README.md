# Experiment data

`draw.py` reads the three JSON files for the planner comparisons and the sampling sweep. The crosswalk example in `crosswalk.npz` is a separate illustration.

The driving augmentation column uses two more files, exported from the benchmark in cy-cheng/dma (docs/08, `results/bench/`):

- `aug_benchmark.json`: TS minus each of the 10 other methods at matched caution on test set t1 (`test_t1_TS1_primary_k10.json`), and the default-margin collision rates (`summary_t1_m03.json`).
- `aug_examples.npz`: three training windows (real, TS alpha 1 and alpha 0 for the same history; 8 history and 12 future points at 0.4 s) and the Argoverse 2 drivable areas and lane boundaries around them, all in the agent frame at t0. Polylines are separated by NaN rows.
- warehouse.pdf shows DSRL in a simulated warehouse (data in warehouse.json and warehouse_paths.npz). A flow-matching policy gets a goal corner and outputs eight waypoints. Aisle centres are crowded, so moving there takes up to 2.8 times as long per metre. The policy never observes the crowding. 96% of the demonstrations keep to the aisle centre and 4% to its sides; about 1% take the fastest lanes, next to the shelves on both legs. Dashed squares are the goal areas. All numbers are means over 4 demonstration sets and 2 RL seeds. Final time and the share on the fastest lanes are averaged over 360k to 400k decisions. "Fails before RL" is the share of the policy's own samples that hit a wall or miss the goal.
  - TS, Const 0.1 (temperature sampling, score times a fixed 0.1) samples were distilled into a new policy before DSRL. Density retrains on the demonstrations weighted by inverse density.
  - α = 1.5 was picked on 4 earlier demonstration sets and confirmed on these 4 new ones (faster than BC on 4 of 4). Const 0.1 ties with TS α = 1.5 (2 of 4 each). The share on the fastest lanes moves by 14 to 27 points between RL seeds, so 50% to 67% is not a ranking.
