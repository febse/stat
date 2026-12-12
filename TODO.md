# TODO

## 04-C-Convolution.ipynb

- Derive $S_3 = S_2 + X_3$ by applying the convolution formula again, and state the general formula for independent discrete $X$ and $Y$.
- State that expected values of sums add and that variances add under independence.
- Add a deterministic code check (e.g. `np.convolve`) and/or a seeded simulation.
- Turn the "continue with $s = 4$ and $s = 5$" prompt into a numbered exercise with a solution, and add practice problems.

## 99-Videos.ipynb

- Two entries are titled "Moments of a Continuous Distribution" and two are titled "Optional", so their headings and anchors are duplicated. Give each video its own heading (for example "Expected value" and "Variance").

## references.bib / references.qmd

- The Kahneman entry has a `file` field with local paths (`/home/amarov/Downloads/...`, `C:\Users\boyko\Zotero\...`). Remove it before publishing.
- Uncited entry: `KAHNEMAN2013ThinkingFastSlow`.

## index.qmd

- The link labelled "Insurance Game" points to the Desmos demand-function calculator, while `04-F` links the actual game at `uni-sofia.vercel.app/games/insurance`.
- The first four notebook links point to `class/` versions and the rest to the full versions. Make this consistent.
- `04-B-2-Practice-Problems-Discrete-Distributions` and `99-Videos` are missing from the notebook list.
- The `class/` folder (31 tracked files) contains stale notebooks from old chapter names (for example `04-A-Law-Of-Large-Numbers`, `05-Moments-Discrete-Distributions`, `09-Important-Discrete-Distributions`). Regenerate it with `scripts/make_class_notebooks.py` and remove obsolete files.
- "Grading: TBA" and "Course notebooks will be linked here as they are added" read as unfinished. The schedule is hardcoded.

## Not reviewed

- `05-Bi-variate-Discrete-Distributions.ipynb` and `08-Testing.ipynb` are not listed in `_quarto.yml`, so they are not part of the book. They are large (about 1 MB and 0.6 MB). Also `lottery.ipynb` and `Manim-Playground.ipynb`.
