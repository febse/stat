"""Simulations for chapter 4 (Important Discrete Distributions).

Run with: uv run python python/ch04b_distributions.py
"""
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

from course_lib.plot_theme import BAR


def plot_binomial_sample(n=6, p=0.3, size=1000, seed=1234):
    """Empirical probability mass function of simulated binomial draws."""
    np.random.seed(seed)
    draws = np.random.binomial(n=n, p=p, size=size)
    grid = sns.displot(x=draws, stat="probability", discrete=True, **BAR)
    plt.xlabel("Number of successes")
    plt.ylabel("Probability")
    return grid.figure


if __name__ == "__main__":
    plot_binomial_sample()
    plt.show()
