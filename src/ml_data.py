import numpy as np
import pandas as pd
from src.monte_carlo import monte_carlo

def generate_dataset(samples=500):
    data = []

    for _ in range(samples):
        tyre_deg = np.random.uniform(0.04, 0.15)
        pit_loss = np.random.uniform(18, 26)
        sc_prob = np.random.uniform(0.0, 0.3)

        results = {}
        for stops in [1, 2, 3]:
            times = monte_carlo(stops, runs=200)
            results[stops] = times.mean()

        best_strategy = min(results, key=results.get)

        data.append([
            tyre_deg,
            pit_loss,
            sc_prob,
            best_strategy
        ])

    return pd.DataFrame(
        data,
        columns=["tyre_deg", "pit_loss", "safety_car_prob", "best_strategy"]
    )