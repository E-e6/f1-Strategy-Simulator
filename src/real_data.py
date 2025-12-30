import pandas as pd

def load_real_race(path):
    df = pd.read_csv(path)
    return df["time"].values