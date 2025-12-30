import numpy as np
from src.simulation import simulate_race
from src.strategy import pit_strategy
from src.config import RACE_LAPS

def monte_carlo(stops, runs=1000):
    results = []

    for _ in range(runs):
        noise = np.random.normal(0, 0.3, RACE_LAPS)
        race = simulate_race(pit_strategy(stops, RACE_LAPS))
        results.append(race.sum() + noise.sum())

    return np.array(results)