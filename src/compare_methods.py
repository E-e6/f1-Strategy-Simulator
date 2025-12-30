from src.genetic import genetic_algorithm
from src.ml_model import train_model
from src.ml_strategy import predict_strategy
from src.simulation import simulate_race

def compare():
    model = train_model()

    ml_choice = predict_strategy(
        model,
        tyre_deg=0.12,
        pit_loss=22,
        sc_prob=0.2
    )

    ga_strategy, ga_time = genetic_algorithm()

    ml_race, _ = simulate_race([20] if ml_choice == 1 else [20, 40])

    print("ML total time:", ml_race.sum())
    print("GA total time:", ga_time)