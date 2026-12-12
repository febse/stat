"""Simulations for chapter 2 (Counting Things).

Run with: uv run python python/ch02_counting.py
"""
import numpy as np
import pandas as pd


def three_dice_sums(n_games=1_000_000, seed=42, sums=(11, 12)):
    """Share of games in which three six-sided dice add up to each value in sums."""
    rng = np.random.default_rng(seed=seed)
    totals = rng.integers(1, 7, size=(n_games, 3)).sum(axis=1)
    return pd.DataFrame(
        {"simulated probability": [np.mean(totals == s) for s in sums]},
        index=pd.Index(sums, name="sum of three dice"),
    )


def lottery_matches(n_games=10_000, seed=3, n_selected=2, n_total=5):
    """Shares of draws with 0, 1, ... matching numbers in a 2 out of 5 lottery.

    The numbers of the player are fixed to {1, 2}. Does it matter if the player
    picks them at random? Try it: draw them the same way as the winning numbers.
    """
    rng = np.random.default_rng(seed=seed)
    player_pick = np.array([1, 2])
    counts = np.zeros(n_selected + 1)
    for _ in range(n_games):
        winners = rng.choice(np.arange(1, n_total + 1), size=n_selected, replace=False)
        counts[np.isin(winners, player_pick).sum()] += 1
    return pd.DataFrame(
        {"simulated probability": counts / n_games},
        index=pd.RangeIndex(n_selected + 1, name="matches"),
    )


if __name__ == "__main__":
    print(three_dice_sums(), lottery_matches(), sep="\n\n")
