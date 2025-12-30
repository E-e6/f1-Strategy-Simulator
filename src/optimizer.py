import numpy as np
from src.monte_carlo import monte_carlo

def find_best_strategy():
    strategies = [1, 2, 3]
    avg_times = {}

    for s in strategies:
        avg_times[s] = monte_carlo(s).mean()

    return min(avg_times, key=avg_times.get), avg_times