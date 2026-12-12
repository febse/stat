"""Simulations for chapter 3 (Conditional Probability).

Run with: uv run python python/ch03_conditional.py
"""
import numpy as np
import pandas as pd


def rejected_shipments(repetitions=10_000, sample_size=5, good=80, defective=20, seed=42):
    """Share of shipments stopped because the sample contains a defective bulb."""
    np.random.seed(seed)
    # 0 represents a good light bulb, 1 represents a defective light bulb
    shipment = np.array([0] * good + [1] * defective)
    rejections = 0
    for _ in range(repetitions):
        sample = np.random.choice(shipment, size=sample_size, replace=False)
        if np.sum(sample) > 0:
            rejections += 1
    return rejections / repetitions


def passerby_strategies(repetitions=10_000, p=0.7, seed=42):
    """Success rates of the three strategies of the tourist (1 is the correct way)."""
    np.random.seed(seed)
    passerby1 = np.random.choice([1, 2], size=repetitions, p=[p, 1 - p])
    passerby2 = np.random.choice([1, 2], size=repetitions, p=[p, 1 - p])
    random_choice = np.random.choice([1, 2], size=repetitions, p=[0.5, 0.5])
    # Follow the passersby if they agree, otherwise choose at random
    ask_both = np.where(passerby1 == passerby2, passerby1, random_choice)
    return pd.DataFrame(
        {"simulated success rate": [np.mean(c == 1) for c in (ask_both, passerby1, random_choice)]},
        index=pd.Index(["1: ask both", "2: follow the first", "3: choose at random"], name="strategy"),
    )


def monty_hall(repetitions=10_000, seed=42):
    """Shares of games won by staying and by switching.

    Without loss of generality the car is always behind door 1.
    """
    np.random.seed(seed)
    first = np.random.choice([1, 2, 3], size=repetitions)
    # The host picks door 2 or 3 at random if the player chose the car,
    # otherwise he must open the only other door with a goat
    opened = np.where(
        first == 1,
        np.random.choice([2, 3], size=repetitions),
        np.where(first == 2, 3, 2),
    )
    switched = np.where(first == 1, np.where(opened == 2, 3, 2), 1)
    return pd.DataFrame(
        {"simulated share of wins": [np.mean(first == 1), np.mean(switched == 1)]},
        index=pd.Index(["stay", "switch"], name="strategy"),
    )


if __name__ == "__main__":
    print(rejected_shipments(), passerby_strategies(), monty_hall(), sep="\n\n")
