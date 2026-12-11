# TODO

## 04-C-Convolution.ipynb

- State the full PMF of $S_2$ (1/16, 2/16, 3/16, 4/16, 3/16, 2/16, 1/16 for $s = 2, \dots, 8$), ideally as a table or plot.
- Derive $S_3 = S_2 + X_3$ by applying the convolution formula again, and state the general formula for independent discrete $X$ and $Y$.
- Finish "The Binomial Distribution Revisited": add a solution and conclude that a sum of $n$ independent Bernoulli($p$) variables is Binomial($n$, $p$) (04-B relies on this).
- State that expected values of sums add and that variances add under independence.
- Add a deterministic code check (e.g. `np.convolve`) and/or a seeded simulation.
- Turn the "continue with $s = 4$ and $s = 5$" prompt into a numbered exercise with a solution, and add practice problems.
- Add a short derivation of the convolution formula (law of total probability and independence).

## 04-D-Law-Of-Large-Numbers.ipynb

- Cell 5 (after the Chebyshev simulation): "The simulated probabilities are always below the Chebyshev bound, as the theorem says they must be" overstates the theorem, which bounds the true probability, not a simulated estimate. Reword (e.g. "are below" / "are consistent with") and mention that the bound is capped at 1 and uninformative for $n = 10$.
- Die exercise (`exr-lln-die`): "less than 0.05" gives $n = 626$ (at $n = 625$ the bound equals 0.05 exactly). Say so, or change the wording to "at most 0.05".
- Cell 7: the "Variability and Sample Size" heading has stray blank lines around it.
- Add a definition box for "converges in probability".
- Compare the Chebyshev bound with exact binomial values or a normal approximation to show how loose it is.
- Cell 4 reuses `np` from an earlier cell and imports `pandas` mid-notebook, so the cells are not independent.

## 04-F-Insurance-Pricing.ipynb

- Task statement: "the sum of the premiums collected in that month" introduces a period that is defined nowhere else. Say what period $N(z)$ refers to.
- Add a derivation of the premium 312.50 that minimizes the default bound: minimize $z^{10} / (z - 250)^2$, which gives $10 (z - 250) = 2z$.
- List the third question (the premium trade-off, "Can a higher premium reduce the risk?") in the task statement.
- Add a seeded simulation with symmetric claims to show how far the actual default probability is below the Chebyshev bound.
- Add exercise solutions or variations (for example, a different standard deviation of the claims).
- Formatting: the task uses "1)", "2)" numbering and a long unlabelled list of external links.

## 06-Continuous-Distributions.ipynb

Errors and likely errors:

- Quantile plot (cell "Visualize the quantiles on the density plot"): it hardcodes 4.5 and 9.5, but the 0.05 and 0.95 quantiles are 4.53 and 9.47. The title claims `P(X < 4.5) = 0.05` etc., which is false (each tail is 0.0478). Use `stats.norm.ppf` for the lines and shading.
- Elevator density cell: the comment says "standard deviation 15" but the standard deviation is $15\sqrt{6} \approx 36.74$.
- Elevator text: "there is evidence that human weights are approximately normally distributed (so we don't need to rely on the central limit theorem)" is unsourced and wrong in general (body weights are right-skewed). Present it as a modelling assumption.
- Elevator result: "less than one percent" is wrong at exactly $L = 565.48$ (the probability is 1%). Say "at most one percent" or "loads above 565.48 give less than 1%".
- CLT wording: "the sum of independent random variables approaches a normal distribution" (the standardized sum does, not the sum). The theorem uses $\xrightarrow{d}$ without introducing convergence in distribution, and says "$X_1, \dots, X_n$ … as $n \to \infty$" instead of a sequence.
- z-tables: the column header `P(x < Z)` has the roles of $x$ and $Z$ swapped (should be $P(Z \le z)$). The quantile table shows `-inf` for $p = 0$.
- Cell with `z` and `quantile`: the bare `z` line is not displayed, because Jupyter shows only the last expression. Use `print`.
- Moments section: misplaced parenthesis, "(it will)\nbe closer to all other points in this interval".

Ambiguities:

- Quantile-function plot: `y_quantile` is computed but unused. The axis labels `F(x)` and `Q(x)` should be `p` and `Q(p)`. There is no `plt.show()`.
- Math delimiters: `\( … \)` mixed with `$ … $`, `\[-1, 1\]` in a heading, a stray `\\` after the uniform PDF, `Var` vs `\text{Var}`.
- Exponential section: $\lambda > 0$ is not stated. The CDF solution omits $F(x) = 0$ for $x < 0$. The expected-value exercise's solution also derives the variance. "Uncentered moment" should be "raw moment". `∫ e^{-λx}` is missing `dx`. The sentence "the time can be … 3.432 attempts" is odd.
- The elevator overlay cell relies on `x` from the earlier density cell, and `fill_betweenx` is unusual compared with the other plots.
- "$P(Y > L) < 0.01$ … $F(L) = 0.99$" mixes strict inequality and equality.

Reproducibility, structure, omissions:

- Unseeded `np.random` in the uniform sample cell and the elevator simulation (`AGENTS.md` asks for seeds).
- Repeated numpy/pandas imports in the z-table cells. Floating-point artefacts in the z-table (`0.30000000000000027`); use `np.round`.
- The chapter title has no `{#sec-…}` label (04-B refers to it only as "the chapter on continuous distributions"). Only one Colab badge (other chapters have class and full).
- The quantile exercise has no solution (values: 4.53 and 9.47).
- No definition box for PDF/CDF, and no note that a density can exceed 1.
- No exercises on the uniform distribution, the CLT or the exponential distribution.
- The exponential section never mentions the memoryless property or the Poisson-process connection.

## 07-Estimation.ipynb

Errors and likely errors:

- Cell "Expected Value and Variance of the ML Estimate": the text says that for expected value and variance "we are interested in … how the estimator behaves in large samples (asymptotically)". Unbiasedness and the variance formula hold for every $n$. Only consistency and normality are asymptotic.
- "This is a general property of the sample proportion of ML estimators" is garbled. "Asymptotically unbiased and consistent" is stated, but here the estimator is exactly unbiased and "consistent" is never defined (link to the law of large numbers, `@thm-wlln`).
- Simulation cell with `p = 0.975` overwrites the true parameter `p = 0.3` set earlier. The confidence-interval plot then hardcodes `0.3`. Use separate names (`quantile_level`) and use `true_p` throughout.
- The mean-estimation simulation names the sample mean `p_ml`, which is misleading (use `mu_ml`).
- Exercise label `ex-estimation-1` should be `exr-estimation-1` (the other chapters use `exr-`, and `ex-` is not a cross-reference type).

Ambiguities:

- Binomial derivation: `p = k/n = k/n` is duplicated, "This is known as maximum likelihood (ML) estimation" appears twice, dividing by $p^{k-1}(1-p)^{n-k-1}$ assumes $0 < p < 1$ (the cases $k = 0$ and $k = n$ are not handled), and no check shows that this is a maximum. The binomial part differentiates the likelihood while the normal part uses the log-likelihood. Use the log-likelihood in both.
- `n = 1,000` inside math renders as "1, 000" in LaTeX. Use `1000` or `1\,000`.
- Stray full stop in "The likelihood function of the sample is given by." before a display equation.
- "Standard error" is used (`estimate ± 2 × standard error`) but never defined. "Sample variance … which you have already seen" may not be true in this course.
- `CI_{95\%}` should be `\text{CI}`.

Omissions:

- No statement of what "95% confidence" means (repeated-sampling interpretation), and no printed coverage count for the plotted intervals.
- Independence and random sampling are not stated explicitly for the Bernoulli model. Sampling without replacement needs the 10% condition (as in 04-B practice problems).
- The asymptotic normality is not justified (cite the central limit theorem, `@thm-central-limit-theorem`).
- $E(\hat\sigma^2_{ML}) = \frac{n-1}{n}\sigma^2$ is not shown, and the substitution of $\hat\mu_{ML}$ is not justified (joint maximization).
- The variance and sample-variance simulation cells have no commentary on the expected values (about 0.9 and 1.0 for $n = 10$).
- The simulation prints the full 100 × 1000 array (`print(simulations)`), and there is no printed comparison of the simulated variance with $p(1-p)/n$.
- Unseeded `np.random` calls. `norm` is imported mid-notebook. The `mle-intro` video has no `.video` block or caption. The exercise has no solution (for reference: $\hat p = 0.231$, 95% interval about $[0.205, 0.257]$, so no claim of more than 35% is possible).
- The chapter has no `{#sec-…}` label and only one Colab badge.

## 99-Videos.ipynb

- Two entries are titled "Moments of a Continuous Distribution" and two are titled "Optional", so their headings and anchors are duplicated. Give each video its own heading (for example "Expected value" and "Variance").
- The anchor `#the-uniform-distribution-on--1-1` is fragile. Give that section an explicit id.
- The chapter-06 videos link to section anchors that may change once the chapter gets labels.

## A-01-Two-Faces-of-e.ipynb

- "Another definition of $e^x$ is that it is its own derivative" is incomplete: $c\,e^x$ also equals its own derivative. Add the initial condition $f(0) = 1$.
- State that $e^x = \lim_{n\to\infty}(1 + x/n)^n$ holds for every real $x$ (04-B uses $x = -\lambda < 0$). The text frames it with positive interest rates.
- The "exact formula" vs "limit formula" wording is misleading: the compound-interest formula with $n$ periods is exact for that $n$, and $10e^{0.1}$ is the limit (continuous compounding).
- Duplicated expression in the three-periods equation (`10 (1 + 0.1/3)^3 = 10 (1 + 0.1/3)^3 = 11.0337`).
- Add the link between the two "faces" (limit and series), for example via the binomial theorem, and a numerical check of the series (partial sums).
- The section "A Taylor Approximation Around 0" is really the Maclaurin series.
- The bibliography has `BERNOULLI1690QuaestionesUsuris` and `OCONNOR2001NumberE`, but the appendix cites neither (it uses a plain link and the year 1683). Cite them, or remove the entries.
- No exercises.

## references.bib / references.qmd

- The Kahneman entry has a `file` field with local paths (`/home/amarov/Downloads/...`, `C:\Users\boyko\Zotero\...`). Remove it before publishing.
- Uncited entries: `KAHNEMAN2013ThinkingFastSlow`, `BERNOULLI1690QuaestionesUsuris`, `OCONNOR2001NumberE`.

## index.qmd

- The link labelled "Insurance Game" points to the Desmos demand-function calculator, while `04-F` links the actual game at `uni-sofia.vercel.app/games/insurance`.
- The first four notebook links point to `class/` versions and the rest to the full versions. Make this consistent.
- `04-B-2-Practice-Problems-Discrete-Distributions` and `99-Videos` are missing from the notebook list.
- The `class/` folder (31 tracked files) contains stale notebooks from old chapter names (for example `04-A-Law-Of-Large-Numbers`, `05-Moments-Discrete-Distributions`, `09-Important-Discrete-Distributions`). Regenerate it with `scripts/make_class_notebooks.py` and remove obsolete files.
- "Grading: TBA" and "Course notebooks will be linked here as they are added" read as unfinished. The schedule is hardcoded.

## Not reviewed

- `05-Bi-variate-Discrete-Distributions.ipynb` and `08-Testing.ipynb` are not listed in `_quarto.yml`, so they are not part of the book. They are large (about 1 MB and 0.6 MB). Also `lottery.ipynb` and `Manim-Playground.ipynb`.
