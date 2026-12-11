# TODO

## 04-C-Convolution.ipynb

- State the full PMF of $S_2$ (1/16, 2/16, 3/16, 4/16, 3/16, 2/16, 1/16 for $s = 2, \dots, 8$), ideally as a table or plot.
- Derive $S_3 = S_2 + X_3$ by applying the convolution formula again, and state the general formula for independent discrete $X$ and $Y$.
- Finish "The Binomial Distribution Revisited": add a solution and conclude that a sum of $n$ independent Bernoulli($p$) variables is Binomial($n$, $p$) (04-B relies on this).
- State that expected values of sums add and that variances add under independence.
- Add a deterministic code check (e.g. `np.convolve`) and/or a seeded simulation.
- Turn the "continue with $s = 4$ and $s = 5$" prompt into a numbered exercise with a solution, and add practice problems.
- Add a short derivation of the convolution formula (law of total probability and independence).
