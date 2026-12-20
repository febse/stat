"""Simulations for chapter 4 (The Law of Large Numbers).

Run with: uv run python python/ch04d_lln.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from course_lib.plot_theme import MEAN, SCATTER


def plot_running_means(number_of_rolls=2000, number_of_series=5, seed=42):
    """Running average of die rolls for several independent series."""
    rng = np.random.default_rng(seed=seed)
    rolls = rng.integers(low=1, high=7, size=(number_of_series, number_of_rolls))
    number_of_observations = np.arange(1, number_of_rolls + 1)
    running_mean = rolls.cumsum(axis=1) / number_of_observations

    fig = plt.figure()
    for series in running_mean:
        plt.plot(number_of_observations, series, linewidth=1)
    plt.axhline(3.5, **MEAN, label="Expected value 3.5")
    plt.xlabel("Number of rolls n")
    plt.ylabel("Average of the first n rolls")
    plt.legend()
    return fig


def chebyshev_table(sizes=(10, 50, 100, 500, 1000), epsilon=0.1, number_of_repetitions=10_000, seed=123):
    """Simulated and exact P(|mean - 0.5| >= epsilon) for n coin tosses, with the bound."""
    rng = np.random.default_rng(seed=seed)
    mu, sigma_squared = 0.5, 0.25
    results = []
    for n in sizes:
        tosses = rng.integers(low=0, high=2, size=(number_of_repetitions, n))
        number_of_heads = tosses.sum(axis=1)
        # Exact value: the number of heads has a Binomial(n, mu) distribution.
        k = np.arange(n + 1)
        exact = stats.binom.pmf(k, n, mu)[np.abs(k - n * mu) >= n * epsilon].sum()
        results.append(
            {
                "n": n,
                # Compare counts instead of averages: in floating point 0.6 - 0.5 is
                # slightly below 0.1, so averages exactly epsilon away would be missed.
                "simulated probability": np.mean(np.abs(number_of_heads - n * mu) >= n * epsilon),
                "exact probability": exact,
                "Chebyshev bound": min(1, sigma_squared / (n * epsilon**2)),
            }
        )
    return pd.DataFrame(results).set_index("n")


def simulate_counties(number_of_counties=500, cancer_risk=0.001, seed=2024):
    """Counties with 100 to 1000 inhabitants who all have the same risk."""
    rng = np.random.default_rng(seed=seed)
    population_sizes = rng.integers(low=100, high=1001, size=number_of_counties)
    counties = []
    for population in population_sizes:
        has_cancer = rng.random(population) < cancer_risk  # one indicator per inhabitant
        counties.append(
            {"population": population, "cases": has_cancer.sum(), "rate in %": 100 * has_cancer.mean()}
        )
    return pd.DataFrame(counties)


def plot_county_rates(counties, cancer_risk=0.001):
    """Observed rate against the population of the county."""
    fig = plt.figure()
    plt.scatter(counties["population"], counties["rate in %"], s=12, **SCATTER)
    plt.axhline(100 * cancer_risk, **MEAN, label=f"True risk {cancer_risk:.1%}")
    plt.xlabel("County population n")
    plt.ylabel("Observed cancer rate (%)")
    plt.legend()
    return fig


if __name__ == "__main__":
    counties = simulate_counties()
    print(chebyshev_table(), counties.head(), sep="\n\n")
    plot_running_means()
    plot_county_rates(counties)
    plt.show()
