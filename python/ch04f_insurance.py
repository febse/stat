"""Simulation for chapter 4 (Pricing an Insurance Policy).

Run with: uv run python python/ch04f_insurance.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from course_lib.plot_theme import C_BLUE, C_ORANGE


def policies(z):
    """Number of policies sold in a month at the premium z."""
    return 24 * (300 / z) ** 10


def default_bound(z, number_of_policies, sigma=100):
    """Chebyshev bound on the probability of default for symmetric claims."""
    return np.minimum(0.5, sigma**2 / (2 * (z - 250) ** 2 * number_of_policies))


def simulate_default(premiums=(260, 2500 / 9, 300, 312.5, 350), number_of_months=100_000, seed=42):
    """Share of months in which the claims exceed the premiums.

    The claims are uniform on [250 - 100 sqrt(3), 250 + 100 sqrt(3)], so they are
    symmetric around 250 and have a standard deviation of 100.
    """
    rng = np.random.default_rng(seed=seed)
    mean_claim = 250
    half_width = 100 * np.sqrt(3)
    results = []
    for premium in premiums:
        number_of_policies = round(policies(premium))
        claims = rng.uniform(
            mean_claim - half_width, mean_claim + half_width, size=(number_of_months, number_of_policies)
        )
        results.append(
            {
                "premium": premium,
                "policies": number_of_policies,
                "simulated P(default)": np.mean(claims.sum(axis=1) > premium * number_of_policies),
                "bound on P(default)": default_bound(premium, number_of_policies),
            }
        )
    return pd.DataFrame(results)


def plot_default(results):
    """Simulated probability of default and the bound against the premium."""
    fig = plt.figure(figsize=(8, 5))
    plt.plot(results["premium"], results["bound on P(default)"], "s--", color=C_ORANGE, label="Chebyshev bound")
    plt.plot(results["premium"], results["simulated P(default)"], "o-", color=C_BLUE, label="Simulation")
    plt.xlabel("Premium $z$ (EUR)")
    plt.ylabel("Probability of default")
    plt.legend()
    return fig


if __name__ == "__main__":
    results = simulate_default()
    print(results.round(3))
    plot_default(results)
    plt.show()
