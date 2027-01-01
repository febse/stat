# Repository Guide for Agents

A template repository for courses built with [Quarto](https://quarto.org/) books and
Jupyter notebooks, using [uv](https://docs.astral.sh/uv/) for Python dependency
management and GitHub Actions for CI build checks and GitHub Pages publishing.

## Using this template

1. Click "Use this template" on GitHub to create a new repository from this one.
2. Update `_variables.yml` with the new repository's URL and GitHub links.
3. Update `_quarto.yml` (title, author) and `pyproject.toml` / `environment.yml`
   (project name).
4. Use `uv run` to run Python commands.
5. Use the conda environment defined in `environment.yml` for running R
   notebooks (if any). The default is Python, R code must not be added unless explicitly requested by the user.
6. Add course notebooks/`.qmd` chapters and list them under `book.chapters` in
   `_quarto.yml`.
7. Run `uv sync` to install dependencies, then `uv run quarto render .` to build
   locally.

## Structure

- `index.qmd` — book landing page.
- `_quarto.yml` — Quarto book configuration: only course-specific values (title, author, chapters); the shared settings come from the `courses` project type (`project: type: courses`).
- `class/` — classroom versions of the notebooks, maintained by hand (not generated).
- `python/` — simulations, one module per chapter (shared code comes from `febse/course-lib`, pinned in `pyproject.toml`); chapters call them from hidden cells and
  show only figures and tables.
- `febse/quarto-courses` extension (installed into `_extensions/`) — the course filters (`notes.lua`, `video-box.lua`, `boxes.lua` for rigor/history, `solutions.lua`) and `courses.css`; enabled by `filters: - courses` in `_quarto.yml`.
- `figures.css` — project CSS (figure scaling).
- `_variables.yml` — reusable Quarto variables (site URL, repo links).
- `references.qmd` / `references.bib` — bibliography.
- `.github/workflows/pr-build.yml` — stub that calls the reusable build workflow of `febse/course-workflows` (renders the book on every PR to `main`).
- `.github/workflows/publish.yml` — stub that calls the reusable publish workflow of `febse/course-workflows` (renders and publishes to GitHub Pages on push to `main`). Quarto version and options are inputs there.
- `pyproject.toml` / `environment.yml` — Python dependencies (uv / conda).
- `.vscode/extensions/accept-marked-changes/` — copy of [febse/accept-marked-changes](https://github.com/febse/accept-marked-changes) v0.1.0, which accepts changes marked with `(YYY)` (Ctrl+Alt+Y). It is not on the Marketplace, so VS Code recommends it from this folder. Do not edit it here.

## Project Rules

These rules define a lightweight standard for working in courses created from this template.

### 1) Scope and intent

- This repo is for course materials (Quarto + Jupyter notebooks).
- Keep changes educational, reproducible, and easy for students to follow.

### 2) File and naming conventions

- Name chapters `PP-CC-Name.ipynb`: part number, chapter number within the part, both two digits, in book order
  (e.g., `04-02-Normal-Distribution.ipynb`). Appendices use `A-CC-Name`.
- Use descriptive, stable file names; avoid renaming files unless necessary.
- Put generated outputs in `_site/`; do not hand-edit generated HTML.

### 3) Notebook authoring rules

- Use clear section headers and short explanatory markdown between code cells.
- Use display math with `$$ ... $$` for multi-line equations.
- Use `$` for inline math.
- Keep notation consistent within each notebook.
- Ensure examples are deterministic when possible (set random seeds in simulation cells).

### 4) Code style in notebooks

- Keep cells focused: one concept/step per cell.
- Avoid hidden state assumptions; cells should run top-to-bottom.
- Use readable variable names (no one-letter names except standard math indices).
- Add brief comments only when they improve learning clarity.

### Plot style

- Every chapter with figures loads `course_lib.plot_theme` (`febse/course-lib`) in a hidden cell before the first figure.
- Use its names (`C_BLUE`, `C_ORANGE`, `MEAN`, `REF`, `BAR`, `SCATTER`, `MARKERS`, `SEQ`, ...); no literal colours in chapters or modules.
- Vermillion is for emphasis only (mean, model curve, highlighted area), not for a data series.

### 5) Mathematical content quality

- State assumptions explicitly before formulas/theorems.
- Distinguish theorem statement vs. proof vs. approximation notes.
- For approximations, include validity conditions.
- Prefer standard symbols/functions.

### Two tiers of detail

- Main text (intuitive): definitions and theorem statements, conditions in plain words, a figure
  or number, a short "why".
- `::: {.rigor title="..."}` boxes hold the more rigorous tier (calculus level); the title names only the topic.
  Box syntax and the other course filters (history, notes, video, solutions) are described in the
  `febse/quarto-courses` extension (`AGENTS.md` in its repo).
- The main text must make sense, and every exercise must be solvable, with all boxes closed.
- Put a box right after the statement it backs up; theorem statements stay outside it.
- Video boxes follow the extension's rules. `uv run course-videos` (from `course-lib`) uses the box titles for the
  Videos page; regenerate `99-Videos.ipynb` with it and do not edit it by hand. `uv run course-strip-metadata *.ipynb` cleans notebooks after a render.
- Solutions are shown only up to `lastSolutionChapter` in `_variables.yml`; appendices always show them.
- Solution, hint and video boxes stay as they are.
- Algebra that students should be able to follow (e.g. rearranging inequalities into a
  confidence interval) stays in the main text.
- Theorems used without proof (e.g. Slutsky) are said to be out of scope.
- So far applied to `02-05-Waiting-Times-and-Rare-Events`, `03-01-Law-Of-Large-Numbers`, `06-03-Covariance-and-Correlation`, `04-02-Normal-Distribution`, `05-02-Confidence-Intervals` and `05-01-Estimation`.

### 6) Quarto and rendering

- Keep `_quarto.yml` as source of truth for build configuration.
- Use markdown/MyST syntax compatible with Quarto.
- Verify rendering of math and theorem blocks before publishing.

### 7) Reproducibility and environment

- Use the project environment (`environment.yml` / `.venv`) when running notebooks.
- Add any new required dependency to the environment definition.
- Avoid OS-specific commands in notebook examples unless noted.

### 8) Contribution workflow

- Make minimal, targeted changes tied to one topic.
- Do not modify unrelated notebooks/content in the same change.
- Keep prose concise and pedagogically clear.
- Run/preview affected notebook(s) before finalizing edits.

### 9) Content safety checks before merge

- No broken LaTeX math blocks.
- No stale references to removed sections/files.
- No execution errors in modified notebook cells.
- No edits to generated artifacts except via normal render process.

### 10) Optional PR checklist

- [ ] Notebook runs top-to-bottom without errors.
- [ ] Math renders correctly in Quarto output.
- [ ] Theorem statements and proofs are clearly separated.
- [ ] Any approximation includes assumptions/conditions.
- [ ] No unrelated files were changed.
