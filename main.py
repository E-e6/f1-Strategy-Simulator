import matplotlib.pyplot as plt
from src.simulation import simulate_race
from src.strategy import pit_strategy
from src.config import RACE_LAPS
from src.monte_carlo import monte_carlo
from src.optimizer import find_best_strategy
from src.ml_model import train_model
from src.ml_strategy import predict_strategy
from src.compare_methods import compare

compare()

model = train_model()

strategy = predict_strategy(
    model,
    tyre_deg=0.11,
    pit_loss=21.5,
    sc_prob=0.18
)

print(f"ML-recommended strategy: {strategy}-stop")

best, results = find_best_strategy()
print("Best strategy:", best)
print(results)

one = monte_carlo(1)
two = monte_carlo(2)

plt.hist(one, bins=40, alpha=0.7, label="1-stop")
plt.hist(two, bins=40, alpha=0.7, label="2-stop")
plt.legend()
plt.title("Monte Carlo Strategy Comparison")
plt.show()

one_stop = simulate_race(pit_strategy(1, RACE_LAPS))
two_stop = simulate_race(pit_strategy(2, RACE_LAPS))

plt.plot(one_stop, label="1-stop")
plt.plot(two_stop, label="2-stop")
plt.xlabel("Lap")
plt.ylabel("Lap Time (s)")
plt.legend()
plt.title("Lap Time Comparison")
plt.show()

print("1-stop total:", one_stop.sum())
print("2-stop total:", two_stop.sum())