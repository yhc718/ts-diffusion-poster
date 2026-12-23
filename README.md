# Team poster

Import the source ZIP directly into Overleaf. Set the main document to main.tex, choose LuaLaTeX and compile. You can also build locally with the command below.

    latexmk -lualatex main.tex

## Editing together

- In `authors.tex`, put your full name in any empty pair of braces. LuaLaTeX sorts all five names by surname (last word) and breaks ties by given name. Empty slots appear last.
- motivation.tex contains the two shared upper columns.
- planning.tex contains the autonomous driving experiment.
- preprocessing.tex contains the driving data augmentation track (middle column). It is a single block, so text flows downward; the "Theoretical analysis" placeholder at the bottom is reserved for Vincent. Keep the column above the references (about 107 cm from the top).
- dsrl.tex contains the DSRL track. The opening comments show how to replace the temporary figure with a PDF. Replace pending text with the actual experimental results.
- references.tex holds the bibliography. Keep the current numbering consistent when adding sources.
- main.tex contains the title and shared layout. The block coordinates are in centimeters from the upper left. Check the PDF for overflow after changing text.

All figures are included. The DSRL column still needs results, and the middle column still needs the theoretical analysis. The finished page is A0 portrait. No Python is needed for typesetting.

## Data and figures


To regenerate the figures, run python3 draw.py with NumPy and Matplotlib. The script looks for IBM Plex Sans in TeX Live. No Python is needed to compile the poster.

- support.pdf is a schematic. The filled density is a two-component Gaussian mixture. The dashed curve illustrates concentration. The blue curve is the normalized tempered density. This figure illustrates the mechanism and does not report experimental measurements.
- scene.pdf uses the paired nuPlan crosswalk example s021 from the separate teaser run. Both views use the same rigid rotation and scale. The car icon marks the start, dots mark the 16 candidate endpoints, the star marks the recorded endpoint and the circle has a 2 m radius. The illustration is separate from the aggregate measurements.
- sweep.pdf compares six alpha settings within the TS sampler on 50 nuPlan scenes, with 16 candidates per scene. Alpha 0 is untempered. At alpha 1.3 vs 0, mean pairwise endpoint distance rose from 1.4942 m to 3.5751 m (2.39 times), and the miss rate fell from 40% to 20%. The official DPM result in the JSON is a separate baseline and is excluded from the sweep plot. The example in scene.pdf compares the official sampler with TS, not alpha 0 with 1.3.
- planners.pdf compares official and TS-only runs at alpha 1 on separate sets of 48 and 32 scenes. For each planner, pwFDE measures the mean pairwise endpoint distance in metres across the 16 candidates, averaged over scenes. Miss% is the percentage of scenes where all 16 endpoints are more than 2 m from the recorded endpoint. The diversity bars use a common 0 to 4 m scale and the miss-rate bars use 0 to 50%.
- aug_examples.pdf shows three windows that TS (alpha 1) added to the predictor's training data in the driving augmentation benchmark, each with the alpha 0 sample for the same history (arm A, same diffusion model) and the real window. Each panel is in the agent frame at t0 on the Argoverse 2 map. The three were picked from 40 random added windows as on-road examples of different maneuvers. Many added windows are not on the road: 35.3% of the added TS windows end off it (alpha 0: 21.5%, real rare windows: 4.1%; 1,000 windows each). The diffusion model sees only the 3.2 s history, not the map.
- aug_forest.pdf is the primary test of the driving augmentation benchmark (cy-cheng/dma, docs/08; held-out test set t1, 600 scenes, 2,516 episodes, 5 seeds per method). Each row is the TS collision rate minus the method's, in percentage points, at the same median lag behind the logged driver (linear interpolation over safety margins 0.3, 1.0 and 2.0 m), with a 95% paired bootstrap interval over scenes and seeds. The figure shows 6 of the 10 pre-registered comparisons. Kinematic synthesis (KINR), constant temperature (L0.4), minority guidance (MIN1.0) and hardness guidance (HG1.0) are left off the poster; none of their intervals excludes 0, and all 10 remain in data/aug_benchmark.json. Holm step-down over all 10 comparisons with family-wise alpha 0.025 per direction: none is significant. The adversarial perturbation (ADV2, a custom PGD acceleration perturbation, not AdvDO) has the only interval that excludes 0, +1.15 pp [+0.30, +1.98], p = 0.005 against a Holm threshold of 0.0025. At the default margin TS collided 4.42% against 8.06% for real data only; at equal caution the difference was -0.49 pp [-1.29, +0.38].
