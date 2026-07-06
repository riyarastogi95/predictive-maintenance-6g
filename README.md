# 🏭 Predictive Maintenance & Anomaly Detection
### Using 6G-Enabled Smart Manufacturing Sensor Data

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Live_App-red?logo=streamlit)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Isolation_Forest-orange?logo=scikitlearn)
![Tableau](https://img.shields.io/badge/Tableau-Analytics-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

> **An end-to-end AI-powered predictive maintenance system that detects anomalous machine behaviour before failure occurs — using unsupervised machine learning on 100,000 real-time sensor readings from 50 machines across 69 days.**

---

## 🔗 Quick Links

| Resource | Link |
|----------|------|
| 🚀 Live Streamlit App | [Open Dashboard](YOUR_STREAMLIT_URL) |
| 📄 Research Paper | [View Paper](YOUR_PAPER_LINK) |
| 📊 Tableau Dashboard | [View Analytics](YOUR_TABLEAU_LINK) |

---

## 📌 Key Results

| Metric | Value |
|--------|-------|
| Total records analysed | 100,000 |
| Machines monitored | 50 |
| Observation period | 69 days (Jan - Mar 2025) |
| Anomalous records detected | 5,000 (5.0%) |
| High Risk records | 2,174 (2.17%) |
| Rapid Escalation events | 15,863 |
| Average Anomaly Score | 39.13 / 100 |
| Highest-risk machine | Machine_007 |

---

## 🧠 Problem Statement

Traditional maintenance systems trigger alerts only when a sensor crosses a fixed threshold — by which point the failure process has already begun. This system instead learns what normal looks like for each machine in each operating mode and flags deviations hours before they become failures.

Three core improvements over rule-based systems:
- Context-aware: separate model per operating mode (Active / Idle / Maintenance)
- Multi-sensor: combines 15 engineered features across all sensors simultaneously
- Temporal: detects machines whose risk is actively escalating, not just elevated

---

## ⚙️ Pipeline

Raw Sensor Data — 100,000 rows, 14 features, 50 machines
            |
            v
Datetime normalisation + Machine ID standardisation
            |
            v
Per-machine 24h rolling baseline computation (8 sensors)
            |
            v
Feature Engineering — 15 features
(sensor deviations, Vibration/Power ratio, Error Rate trend, PM Score decay)
            |
            v
StandardScaler normalisation
            |
            v
Isolation Forest — trained separately per Operation Mode
(Active model / Idle model / Maintenance model)
            |
            v
Anomaly Score (0-100) + Risk Classification (Low / Medium / High)
            |
            v
Temporal Analysis — 24h rolling average + Rapid Escalation Flag
            |
            v
Streamlit Real-Time Dashboard + Tableau Analytics Dashboard

---

## 🗂️ Project Structure
---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.11 |
| ML Model | Scikit-Learn Isolation Forest |
| Feature Engineering | Pandas, NumPy |
| Visualisation | Plotly, Matplotlib, Seaborn |
| Web Dashboard | Streamlit |
| Analytics Dashboard | Tableau Public |
| Notebooks | Jupyter |
| Dataset | Thales Group Manufacturing (100K rows, 14 features) |

---

## 📁 Dataset

| Field | Description |
|-------|-------------|
| Temperature_C | Machine operating temperature |
| Vibration_Hz | Mechanical vibration frequency |
| Power_Consumption_kW | Electrical power draw |
| Network_Latency_ms | 6G network round-trip latency |
| Packet_Loss_% | 6G network packet loss rate |
| Error_Rate_% | Process error rate |
| Production_Speed_units_per_hr | Units produced per hour |
| Quality_Control_Defect_Rate_% | Output defect percentage |
| Predictive_Maintenance_Score | Manufacturer health score |
| Operation_Mode | Active / Idle / Maintenance |

---

## 📊 Dashboard Modules

| Module | Description |
|--------|-------------|
| 1 PM Overview | Fleet-wide risk distribution bar chart + pie chart |
| 2 Anomaly Dashboard | Per-machine score trends + sensor deviation lines |
| 3 Maintenance Alert Panel | Prioritised high-risk records with escalation flags |
| 4 Historical Risk Analysis | 24h rolling average + before/after maintenance comparison |

---

## 🚀 Run Locally

```bash
git clone https://github.com/riyarastogi95/predictive-maintenance-6g.git
cd predictive-maintenance-6g
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

---

## 📄 Research Output

- Research Paper — 10-section academic paper
- Executive Summary — 1-page government policy brief

Both in the /docs folder.

---

## 👩‍💻 Author

**Riya Rastogi** | Data Science and Machine Learning Research | June 2026

---

## 📜 License

MIT License
