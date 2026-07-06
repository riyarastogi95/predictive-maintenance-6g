import pandas as pd

def load_raw():
    df = pd.read_csv("../data/raw/manufacturing_data.csv")
    df["Datetime"] = pd.to_datetime(df["Datetime"])
    return df

def load_features():
    df = pd.read_csv("../data/processed/manufacturing_features.csv")
    df["Datetime"] = pd.to_datetime(df["Datetime"])
    return df

def load_scored():
    df = pd.read_csv("../data/processed/manufacturing_scored.csv")
    df["Datetime"] = pd.to_datetime(df["Datetime"])
    return df

def load_final():
    df = pd.read_csv("../data/processed/manufacturing_final.csv")
    df["Datetime"] = pd.to_datetime(df["Datetime"])
    return df
