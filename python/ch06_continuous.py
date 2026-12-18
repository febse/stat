"""Simulations for chapter 6 (Continuous Distributions).

Run with: uv run python python/ch06_continuous.py
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from plot_theme import BAR, C_BLUE, C_VERMILLION, FAINT, REF


def uniform_draws(size=10, seed=42):
    """Random values from the uniform distribution on [-1, 1]."""
    return np.random.default_rng(seed=seed).uniform(low=-1, high=1, size=size)


def weight_sums(num_samples=10_000, group_size=6, mean=80, sd=15, seed=2024):
    """Total weight of groups of persons with normally distributed weights."""
    rng = np.random.default_rng(seed=seed)
    return rng.normal(mean, sd, (num_samples, group_size)).sum(axis=1)


def plot_weight_sums(sums, group_size=6, mean=80, sd=15, limit=500):
    """Histogram of the simulated sums with the normal density."""
    fig = plt.figure()
    plt.hist(sums, bins=40, density=True, label="Simulated sums", **BAR)
    grid = np.linspace(400, 560, 500)
    density = stats.norm.pdf(grid, loc=group_size * mean, scale=sd * np.sqrt(group_size))
    plt.plot(grid, density, color=C_VERMILLION, label=r"Normal density N(480, $6 \times 15^2)$")
    plt.axvline(limit, **REF, label=f"{limit} kg threshold")
    plt.xlabel("Sum of weights")
    plt.ylabel("Density")
    plt.title("Histogram of Sums with Normal Overlay")
    plt.xlim(400, 560)
    plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=3)
    return fig


def coin_toss_probability(tosses=3600, low=1770, high=1830):
    """Exact binomial probability of low to high heads (both included) with a fair coin."""
    return stats.binom.cdf(high, tosses, 0.5) - stats.binom.cdf(low - 1, tosses, 0.5)


def plot_de_moivre(tosses=3600, low=1770, high=1830):
    """Binomial probabilities of the number of heads with the normal curve."""
    fig = plt.figure(figsize=(8, 4))
    mean, sd = tosses / 2, np.sqrt(tosses) / 2
    heads = np.arange(int(mean - 3.5 * sd), int(mean + 3.5 * sd) + 1)
    probability = stats.binom.pmf(heads, tosses, 0.5)
    inside = (heads >= low) & (heads <= high)
    bar = dict(width=1, edgecolor="white", linewidth=0.3)
    plt.bar(heads[~inside], probability[~inside], color=FAINT, alpha=0.5, label="Other numbers of heads", **bar)
    plt.bar(heads[inside], probability[inside], color=C_BLUE, alpha=0.8, label=f"{low} to {high} heads", **bar)
    plt.plot(heads, stats.norm.pdf(heads, mean, sd), color=C_VERMILLION, label=f"Normal density N({mean:.0f}, {sd:.0f}²)")
    plt.axvline(low, **REF, label=f"Boundaries: {low} and {high}")
    plt.axvline(high, **REF)
    plt.xlabel(f"Number of heads in {tosses} tosses")
    plt.ylabel("Probability")
    plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=2)
    return fig


if __name__ == "__main__":
    print(uniform_draws())
    sums = weight_sums()
    print((sums > 500).sum(), "of", len(sums), "groups are heavier than 500 kg")
    plot_weight_sums(sums)
    print(f"P(1770 to 1830 heads in 3600 tosses) = {coin_toss_probability():.4f}")
    plot_de_moivre()
    plt.show()
