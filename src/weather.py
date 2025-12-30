import numpy as np

def weather_radar(total_laps, rain_start_prob=0.15):
    """
    Returns array:
    0 = dry
    1 = wet
    """
    weather = np.zeros(total_laps)
    rain_triggered = False

    for lap in range(total_laps):
        if not rain_triggered and np.random.rand() < rain_start_prob:
            rain_triggered = True
        weather[lap] = 1 if rain_triggered else 0

    return weather
