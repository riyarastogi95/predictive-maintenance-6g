import pandas as pd, numpy as np

def temporal_risk_features(df):
    df = df.sort_values(["Machine_ID","Datetime"]).copy()
    df["Anomaly_Score_24h_avg"] = df.groupby("Machine_ID")["Anomaly_Score"].transform(
        lambda s: s.rolling(24, min_periods=6).mean())
    df["Anomaly_Score_Change_24h"] = df.groupby("Machine_ID")["Anomaly_Score"].transform(
        lambda s: s.diff(periods=24))
    df["Rapid_Escalation_Flag"] = df["Anomaly_Score_Change_24h"] > 20
    return df

def post_maintenance_comparison(df):
    results = []
    for machine_id, g in df.groupby("Machine_ID"):
        g = g.sort_values("Datetime").reset_index(drop=True)
        for idx in g.index[g["Operation_Mode"].str.lower() == "maintenance"]:
            before = g.loc[max(0,idx-48):idx-1, "Anomaly_Score"].mean()
            after = g.loc[idx+1:idx+48, "Anomaly_Score"].mean()
            if pd.notna(before) and pd.notna(after):
                results.append({"Machine_ID":machine_id,
                    "Avg_Anomaly_Before":round(before,2),
                    "Avg_Anomaly_After":round(after,2),
                    "Improvement":round(before-after,2)})
    return pd.DataFrame(results)
