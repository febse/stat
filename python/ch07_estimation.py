"""Simulations for chapter 7 (Estimation).

Run with: uv run python python/ch07_estimation.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import binom, norm

from course_lib.plot_theme import BAR, C_BLUE, C_VERMILLION, REF


def plot_likelihood(k=300, n=1000):
    """Likelihood of p for k successes in n trials, with its maximum at k/n."""
    fig = plt.figure()
    p = np.linspace(0.2, 0.4, 401)
    plt.plot(p, binom.pmf(k, n, p), color=C_VERMILLION, label="Likelihood")
    plt.axvline(k / n, **REF, label=f"k/n = {k / n}")
    plt.xlabel("p")
    plt.ylabel(f"P(X = {k})")
    plt.title(f"Likelihood of p for {k} successes in {n} trials")
    plt.legend()
    return fig


def proportion_estimates(n_samples=100, n=1000, p=0.3, seed=42):
    """ML estimates (sample proportions) from n_samples samples of size n."""
    rng = np.random.default_rng(seed=seed)
    return rng.binomial(1, p, (n_samples, n)).mean(axis=1)


def plot_estimates(p_ml):
    """Histogram of the estimates with a normal density."""
    fig = plt.figure()
    plt.hist(p_ml, bins=20, density=True, **BAR)
    x = np.linspace(p_ml.min(), p_ml.max(), 100)
    plt.plot(x, norm.pdf(x, p_ml.mean(), p_ml.std()), color=C_VERMILLION, label="Normal density")
    plt.xlabel("ML estimate")
    plt.ylabel("Density")
    plt.title("Histogram of ML estimates with Normal overlay")
    plt.legend()
    return fig


def standardize(p_ml, n=200, p=0.3):
    """Standardized estimates, with the standard error estimated from each sample."""
    return (p_ml - p) / np.sqrt(p_ml * (1 - p_ml) / n)


def plot_standardized(p_ml_std):
    """Histogram of the standardized estimates with the standard normal density."""
    fig = plt.figure()
    plt.hist(p_ml_std, bins=20, density=True, label="Standardized ML estimates", **BAR)
    z = np.linspace(-4, 4, 100)
    plt.plot(z, norm.pdf(z), color=C_VERMILLION, label="Standard normal density")
    plt.axvline(-1.96, **REF)
    plt.axvline(1.96, **REF)
    plt.xlabel("Standardized ML estimate")
    plt.ylabel("Density")
    plt.title("Histogram of Standardized ML estimates with Standard Normal overlay")
    plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2)
    return fig


def confidence_intervals(p_ml, n=200, alpha=0.05):
    """Confidence interval for p from each estimate."""
    z = norm.ppf(1 - alpha / 2)
    se = np.sqrt(p_ml * (1 - p_ml) / n)
    return pd.DataFrame({"estimate": p_ml, "lower": p_ml - z * se, "upper": p_ml + z * se})


def plot_intervals(intervals, p=0.3):
    """Intervals that contain p in green, the others in red."""
    fig = plt.figure(figsize=(8, 6))
    for i, row in enumerate(intervals.itertuples()):
        covers = row.lower <= p <= row.upper
        color, marker = (C_BLUE, "o") if covers else (C_VERMILLION, "X")
        plt.plot([i, i], [row.lower, row.upper], color=color, linewidth=1.5)
        plt.plot(i, row.estimate, marker, color=color, markersize=5 if covers else 8)
    plt.axhline(p, **REF, label=f"True p={p}")
    plt.plot([], [], "o-", color=C_BLUE, markersize=5, label="Contains p")
    plt.plot([], [], "X-", color=C_VERMILLION, markersize=8, label="Misses p")
    plt.ylim(0.1, 0.5)
    plt.xlabel("Sample index")
    plt.ylabel("Estimated probability and 95% CI")
    plt.title("95% Confidence Intervals for Each Sample")
    plt.legend()
    return fig


def normal_estimates(n_samples=10_000, n=10, seed=42):
    """Averages over many samples of the estimates of the mean 0 and the variance 1."""
    samples = np.random.default_rng(seed=seed).normal(0, 1, (n_samples, n))
    return {
        "mean": samples.mean(axis=1).mean(),
        "variance_ml": samples.var(axis=1, ddof=0).mean(),
        "variance_corrected": samples.var(axis=1, ddof=1).mean(),
    }


if __name__ == "__main__":
    plot_likelihood()
    plot_estimates(proportion_estimates())
    p_ml = proportion_estimates(n=200, seed=3)
    plot_standardized(standardize(p_ml))
    plot_intervals(confidence_intervals(p_ml[:50]))
    print(normal_estimates())
    plt.show()
