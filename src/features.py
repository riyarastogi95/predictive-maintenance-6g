import pandas as pd, numpy as np

SENSOR_COLS = ["Temperature_C","Vibration_Hz","Power_Consumption_kW",
    "Network_Latency_ms","Packet_Loss_%","Quality_Control_Defect_Rate_%",
    "Production_Speed_units_per_hr","Error_Rate_%"]

def compute_baselines(df):
    baselines = df.groupby(["Machine_ID","Operation_Mode"])[SENSOR_COLS].agg(["mean","std"])
    baselines.columns = ["_".join(c) for c in baselines.columns]
    return baselines.reset_index()

def add_engineered_features(df, baselines):
    df = df.copy()
    if "Datetime" not in df.columns:
        df["Datetime"] = pd.to_datetime(df["Date"] + " " + df["Timestamp"], dayfirst=True)
    df = df.sort_values(["Machine_ID","Datetime"])
    for col in SENSOR_COLS:
        roll = df.groupby("Machine_ID")[col].transform(
            lambda s: s.rolling(24, min_periods=6).mean())
        df[f"{col}_dev_from_baseline"] = df[col] - roll
    df["Vibration_to_Power_Ratio"] = df["Vibration_Hz"] / df["Power_Consumption_kW"].replace(0, np.nan)
    df["Error_Rate_Trend_6h"] = df.groupby("Machine_ID")["Error_Rate_%"].transform(
        lambda s: s.diff().rolling(6, min_periods=2).mean())
    df["PM_Score_Decay_24h"] = df.groupby("Machine_ID")["Predictive_Maintenance_Score"].transform(
        lambda s: s.diff(periods=24))
    return df.fillna(0)
