import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Predictive Maintenance Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("data/processed/manufacturing_final.csv")
    df["Datetime"] = pd.to_datetime(df["Datetime"], dayfirst=True, errors="coerce")
    df["Date"] = pd.to_datetime(df["Date"], dayfirst=True, errors="coerce")
    return df

df = load_data()

st.title("Predictive Maintenance & Anomaly Detection — 6G Smart Manufacturing")

st.sidebar.header("Filters")
machine_list = sorted(df["Machine_ID"].unique())
selected_machines = st.sidebar.multiselect("Machine selector", machine_list, default=machine_list[:5])
risk_threshold = st.sidebar.slider("Risk threshold (Anomaly Score)", 0, 100, 70)
date_min, date_max = df["Date"].min(), df["Date"].max()
date_range = st.sidebar.date_input("Time window", value=(date_min, date_max))
operation_modes = st.sidebar.multiselect("Operation mode filter",
    df["Operation_Mode"].unique(), default=list(df["Operation_Mode"].unique()))

fdf = df[
    df["Machine_ID"].isin(selected_machines) &
    df["Operation_Mode"].isin(operation_modes) &
    (df["Date"] >= pd.to_datetime(date_range[0])) &
    (df["Date"] <= pd.to_datetime(date_range[1]))
]

st.header("1. Predictive Maintenance Overview")
col1, col2 = st.columns([2, 1])
with col1:
    risk_counts = fdf.groupby(["Machine_ID","Maintenance_Risk_Level"]).size().reset_index(name="Count")
    fig = px.bar(risk_counts, x="Machine_ID", y="Count", color="Maintenance_Risk_Level",
        title="Risk Distribution Across Machines",
        color_discrete_map={"Low Risk":"green","Medium Risk":"orange","High Risk":"red"})
    st.plotly_chart(fig, use_container_width=True)
with col2:
    st.metric("High-Risk Assets", fdf[fdf["Anomaly_Score"] >= risk_threshold]["Machine_ID"].nunique())
    st.metric("Avg Anomaly Score", round(fdf["Anomaly_Score"].mean(), 2))
    st.metric("Total Records", len(fdf))

st.header("2. Machine Anomaly Dashboard")
trend = fdf.groupby(["Date","Machine_ID"])["Anomaly_Score"].mean().reset_index()
fig2 = px.line(trend, x="Date", y="Anomaly_Score", color="Machine_ID",
    title="Anomaly Score Trends per Machine")
fig2.add_hline(y=risk_threshold, line_dash="dash", line_color="red", annotation_text="Risk Threshold")
st.plotly_chart(fig2, use_container_width=True)

dev_cols = [c for c in fdf.columns if c.endswith("_dev_from_baseline")]
if dev_cols:
    dev_long = fdf.melt(id_vars=["Date","Machine_ID"], value_vars=dev_cols,
        var_name="Sensor", value_name="Deviation")
    fig3 = px.line(dev_long.groupby(["Date","Sensor"])["Deviation"].mean().reset_index(),
        x="Date", y="Deviation", color="Sensor", title="Sensor Deviation from Baseline")
    st.plotly_chart(fig3, use_container_width=True)

st.header("3. Maintenance Alert Panel")
alerts = fdf[fdf["Anomaly_Score"] >= risk_threshold].sort_values("Anomaly_Score", ascending=False)
st.write(f"**{len(alerts)} high-risk records** at threshold >= {risk_threshold}")
st.dataframe(alerts[["Machine_ID","Date","Operation_Mode","Anomaly_Score",
    "Maintenance_Risk_Level","Rapid_Escalation_Flag"]].head(50), use_container_width=True)

st.header("4. Historical Risk Analysis")
hist = fdf.groupby(["Date","Machine_ID"])["Anomaly_Score_24h_avg"].mean().reset_index()
fig4 = px.line(hist, x="Date", y="Anomaly_Score_24h_avg", color="Machine_ID",
    title="24h Rolling Anomaly Score")
fig4.add_hline(y=risk_threshold, line_dash="dash", line_color="red")
st.plotly_chart(fig4, use_container_width=True)

try:
    post = pd.read_csv("outputs/csv_for_tableau/post_maintenance_comparison.csv")
    post_long = post.melt(id_vars="Machine_ID",
        value_vars=["Avg_Anomaly_Before","Avg_Anomaly_After"],
        var_name="Period", value_name="Score")
    fig5 = px.bar(post_long, x="Machine_ID", y="Score", color="Period", barmode="group",
        title="Anomaly Score Before vs After Maintenance")
    st.plotly_chart(fig5, use_container_width=True)
except FileNotFoundError:
    st.info("No post-maintenance data found.")
