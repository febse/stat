"""Simulations for chapter 4 (Discrete Distributions).

Run with: uv run python python/ch04a_discrete.py
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from course_lib.plot_theme import BAR, C_BLUE, C_ORANGE


def coin_game(n_games=1000, seed=42):
    """Two tosses per game (1 is heads) and a payoff of 1 EUR for at least one head."""
    rng = np.random.default_rng(seed=seed)
    games = pd.DataFrame(rng.integers(low=0, high=2, size=(n_games, 2)), columns=["toss1", "toss2"])
    games["payoff"] = ((games["toss1"] + games["toss2"]) > 0).astype(int)
    return games


def payoff_shares(games):
    """How often each payoff occurred."""
    counts = games["payoff"].value_counts()
    return pd.DataFrame({"games": counts, "share": counts / len(games)})


def plot_payoff_shares(games):
    """Empirical probability mass function of the payoff."""
    grid = sns.displot(x="payoff", data=games, stat="probability", **BAR)
    plt.xlabel("Payoff")
    plt.ylabel("Proportions")
    return grid.figure


def plot_two_games(outcomes_1, probabilities_1, outcomes_2, probabilities_2, n_games=1000, seed=42):
    """Play each of two games n_games times and plot the empirical frequencies and means."""
    rng = np.random.default_rng(seed=seed)
    games = [
        ("Game 1", outcomes_1, probabilities_1, C_BLUE, "--"),
        ("Game 2", outcomes_2, probabilities_2, C_ORANGE, ":"),
    ]
    width = 0.15

    fig, ax = plt.subplots(figsize=(7, 4))
    # The bars of the two games are shifted so that they stand next to each other
    for (name, outcomes, probabilities, color, line_style), shift in zip(games, (-width / 2, width / 2)):
        results = rng.choice(outcomes, size=n_games, p=probabilities)
        frequencies = [np.mean(results == outcome) for outcome in outcomes]
        ax.bar(np.asarray(outcomes) + shift, frequencies, width=width, color=color, label=name, **BAR)
        ax.axvline(
            results.mean(), color=color, linestyle=line_style, linewidth=2,
            label=f"Simulated mean, {name.lower()} = {results.mean():.2f}",
        )

    ax.set_xlabel("Payoff")
    ax.set_ylabel("Relative frequency")
    ax.set_title(f"Comparison of Two Games: {n_games} Simulated Plays of Each")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=2)
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    games = coin_game()
    print(games.head(), payoff_shares(games), sep="\n\n")
    plot_payoff_shares(games)
    plot_two_games([-1, 1], [0.5, 0.5], [-2, 2], [0.5, 0.5])
    plt.show()
