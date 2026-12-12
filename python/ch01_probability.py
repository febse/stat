"""Simulations for chapter 1 (Probability).

Run with: uv run python python/ch01_probability.py
"""
import numpy as np
import pandas as pd


def monty_hall_doors(n_games=10, seed=1234):
    """Pick one of three doors at random in every game and count what is behind it.

    Change n_games to 10_000 to see the shares settle near 2/3 and 1/3.
    """
    doors = pd.DataFrame({"behind_the_door": ["goat", "goat", "car"]})
    played = doors.sample(n=n_games, replace=True, random_state=seed)
    counts = played["behind_the_door"].value_counts()
    return pd.DataFrame({"games": counts, "share": counts / n_games})


def coin_flips(n_games=10, seed=1234):
    """Three coin flips per game (1 is heads, 0 is tails)."""
    np.random.seed(seed)
    flips = np.random.choice([1, 0], size=[n_games, 3])
    return pd.DataFrame(
        flips,
        columns=["flip 1", "flip 2", "flip 3"],
        index=pd.RangeIndex(1, n_games + 1, name="game"),
    )


def die_rolls(n_games=10, seed=1234):
    """Two rolls of a four-sided die per game and the events A, B, C and D.

    A: the sum is 7. B: the sum is odd. C: the first roll is greater than
    the second. D: the two rolls are the same.
    """
    np.random.seed(seed)
    rolls = np.random.choice([1, 2, 3, 4], size=[n_games, 2])
    total = rolls.sum(axis=1)
    return pd.DataFrame(
        {
            "roll 1": rolls[:, 0],
            "roll 2": rolls[:, 1],
            "A": total == 7,
            "B": total % 2 != 0,
            "C": rolls[:, 0] > rolls[:, 1],
            "D": rolls[:, 0] == rolls[:, 1],
        },
        index=pd.RangeIndex(1, n_games + 1, name="game"),
    )


if __name__ == "__main__":
    print(monty_hall_doors(), coin_flips(), die_rolls(), sep="\n\n")
