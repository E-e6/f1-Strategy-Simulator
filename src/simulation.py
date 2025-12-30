import numpy as np
from src.tyres import tyre_degradation
from src.config import *
from src.weather import weather_radar

def simulate_race(stops, weather_on=True):
    lap_times = []
    pit_laps = stops
    stint_lap = 0

    weather = weather_radar(RACE_LAPS) if weather_on else [0]*RACE_LAPS

    for lap in range(RACE_LAPS):
        wet_penalty = 5.0 if weather[lap] == 1 else 0.0

        if lap in pit_laps:
            stint_lap = 0
            lap_time = BASE_LAP_TIME + PIT_STOP_LOSS
        else:
            fuel_effect = FUEL_PENALTY_PER_LAP * (RACE_LAPS - lap)
            tyre_effect = tyre_degradation(stint_lap, TYRE_DEGRADATION_RATE)
            lap_time = BASE_LAP_TIME + fuel_effect + tyre_effect + wet_penalty
            stint_lap += 1

        lap_times.append(lap_time)

    return np.array(lap_times), weather

def simulate_race(stops):
    lap_times = []
    pit_laps = stops
    stint_lap = 0

    for lap in range(RACE_LAPS):
        if lap in pit_laps:
            stint_lap = 0
            lap_time = BASE_LAP_TIME + PIT_STOP_LOSS
        else:
            fuel_effect = FUEL_PENALTY_PER_LAP * (RACE_LAPS - lap)
            tyre_effect = tyre_degradation(stint_lap, TYRE_DEGRADATION_RATE)
            lap_time = BASE_LAP_TIME + fuel_effect + tyre_effect
            stint_lap += 1

        lap_times.append(lap_time)

    return np.array(lap_times)