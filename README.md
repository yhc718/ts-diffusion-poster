# Team poster

Download the source ZIP from GitHub to import the project into Overleaf. Set the main document to main.tex, choose LuaLaTeX and compile. You can also build locally with the command below.

    latexmk -lualatex main.tex

## Editing together

- In `authors.tex`, put your full name in any empty pair of braces. LuaLaTeX sorts all five names by surname (last word) and breaks ties by given name. Empty slots appear last.
- motivation.tex contains the two shared upper columns.
- planning.tex contains the autonomous driving experiment.
- preprocessing.tex and dsrl.tex each contain one track. The opening comments show how to replace the temporary figure with a PDF. Replace pending text with the actual experimental results.
- references.tex holds the bibliography. Keep the current numbering consistent when adding sources.
- main.tex contains the title and shared layout. The block coordinates are in centimeters from the upper left. Check the PDF for overflow after changing text.

All figures are included. The two draft columns still need results. The finished page is A0 portrait. No Python is needed for typesetting.

## Data and figures


To regenerate the figures, run python3 draw.py with NumPy and Matplotlib. The script looks for IBM Plex Sans in TeX Live. No Python is needed to compile the poster.

- support.pdf is a schematic. The filled density is a two-component Gaussian mixture. The dashed curve illustrates concentration. The blue curve is the normalized tempered density. This figure illustrates the mechanism and does not report experimental measurements.
- scene.pdf uses the paired nuPlan crosswalk example s021 from the separate teaser run. Both views use the same rigid rotation and scale. The car icon marks the start, dots mark the 16 candidate endpoints, the star marks the recorded endpoint and the circle has a 2 m radius. The illustration is separate from the aggregate measurements.
- sweep.pdf uses the original 50-scene Diffusion Planner sweep. Spread is the mean pairwise distance between endpoints. The official sampler is the baseline for the reported 5.0× spread ratio and the 50% to 20% miss rate. The alpha-zero control has a 40% miss rate.
- planners.pdf compares official and TS-only runs at alpha 1 on separate sets of 48 and 32 scenes. Only the plotted measurements are included in the JSON files.
