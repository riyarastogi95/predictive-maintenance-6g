import pandas as pd, numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib

FEATURE_COLS = ["Temperature_C","Vibration_Hz","Power_Consumption_kW",
    "Network_Latency_ms","Packet_Loss_%","Quality_Control_Defect_Rate_%",
    "Production_Speed_units_per_hr","Error_Rate_%",
    "Temperature_C_dev_from_baseline","Vibration_Hz_dev_from_baseline",
    "Power_Consumption_kW_dev_from_baseline","Error_Rate_%_dev_from_baseline",
    "Vibration_to_Power_Ratio","Error_Rate_Trend_6h","PM_Score_Decay_24h"]

def train_isolation_forests(df, contamination=0.05):
    models, scalers = {}, {}
    for mode, group in df.groupby("Operation_Mode"):
        X = group[FEATURE_COLS].values
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        model = IsolationForest(n_estimators=200, contamination=contamination, random_state=42, n_jobs=-1)
        model.fit(X_scaled)
        models[mode] = model
        scalers[mode] = scaler
    return models, scalers

def score_anomalies(df, models, scalers):
    df = df.copy()
    df["Anomaly_Score"] = np.nan
    df["Is_Anomaly"] = False
    for mode, group in df.groupby("Operation_Mode"):
        idx = group.index
        X_scaled = scalers[mode].transform(group[FEATURE_COLS].values)
        raw = models[mode].decision_function(X_scaled)
        preds = models[mode].predict(X_scaled)
        norm = (raw.max() - raw) / (raw.max() - raw.min())
        df.loc[idx, "Anomaly_Score"] = (norm * 100).round(2)
        df.loc[idx, "Is_Anomaly"] = preds == -1
    return df
