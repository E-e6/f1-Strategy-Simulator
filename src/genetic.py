import random
import numpy as np
from src.simulation import simulate_race
from src.config import RACE_LAPS

def random_strategy():
    stops = sorted(random.sample(range(5, RACE_LAPS-5), 2))
    return stops

def fitness(strategy):
    race, _ = simulate_race(strategy)
    return race.sum()

def genetic_algorithm(
    population_size=20,
    generations=30,
    mutation_rate=0.2
):
    population = [random_strategy() for _ in range(population_size)]

    for _ in range(generations):
        population = sorted(population, key=fitness)
        new_pop = population[:5]  # elitism

        while len(new_pop) < population_size:
            parent = random.choice(population[:10])
            child = parent[:]

            if random.random() < mutation_rate:
                child[random.randint(0, 1)] += random.randint(-3, 3)
                child = sorted(child)

            new_pop.append(child)

        population = new_pop

    best = min(population, key=fitness)
    return best, fitness(best)