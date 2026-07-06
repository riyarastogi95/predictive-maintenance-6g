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

Traditional maintenance systems trigger alerts only when a sensor crosses a fixed threshold — by which point the failure process has already begun. This system learns what **normal looks like for each machine in each operating mode** and flags deviations hours before they become failures.

**Three core improvements over rule-based systems:**
- ✅ Context-aware: separate model per operating mode (Active / Idle / Maintenance)
- ✅ Multi-sensor: combines 15 engineered features across all sensors simultaneously
- ✅ Temporal: detects machines whose risk is actively escalating, not just elevated

---

## ⚙️ Pipeline
┌─────────────────────────────────────────────────┐
│   Raw Sensor Data                               │
│   100,000 rows · 14 features · 50 machines     │
└──────────────────────┬──────────────────────────┘
│
▼
┌─────────────────────────────────────────────────┐
│   Data Preprocessing                            │
│   Datetime fix · Machine ID standardisation     │
└──────────────────────┬──────────────────────────┘
│
▼
┌─────────────────────────────────────────────────┐
│   Feature Engineering — 15 Features             │
│   · 8 sensor deviations from 24h rolling mean   │
│   · Vibration / Power ratio                     │
│   · Error Rate 6h trend                         │
│   · PM Score 24h decay                          │
└──────────────────────┬──────────────────────────┘
│
▼
┌─────────────────────────────────────────────────┐
│   Isolation Forest (per Operation Mode)         │
│   Active model · Idle model · Maintenance model │
└──────────────────────┬──────────────────────────┘
│
▼
┌─────────────────────────────────────────────────┐
│   Anomaly Score (0–100)                         │
│   Low Risk (<40) · Medium (40-69) · High (≥70)  │
└──────────────────────┬──────────────────────────┘
│
▼
┌─────────────────────────────────────────────────┐
│   Temporal Analysis                             │
│   24h rolling avg · Rapid Escalation Flag       │
└──────────────────────┬──────────────────────────┘
│
▼
┌───────────────────┐     ┌───────────────────────┐
│  Streamlit App    │     │   Tableau Dashboard    │
│  Real-time        │     │   Analytics            │
│  Monitoring       │     │   & Reporting          │
└───────────────────┘     └───────────────────────┘

---

## 🗂️ Project Structure
predictive-maintenance-6g/
├── 📓 notebooks/
│   ├── 01_eda.ipynb                         # Exploratory data analysis
│   ├── 02_feature_engineering.ipynb         # Feature construction pipeline
│   ├── 03_anomaly_detection.ipynb           # Isolation Forest training & scoring
│   └── 04_risk_and_temporal_analysis.ipynb  # Temporal risk + KPI exports
│
├── 🐍 src/
│   ├── features.py     # Feature engineering functions
│   ├── modeling.py     # Isolation Forest training & scoring
│   ├── risk.py         # Temporal risk & escalation flagging
│   └── loader.py       # Centralised data loading
│
├── 🖥️ app/
│   └── streamlit_app.py   # 4-module interactive dashboard
│
├── 📁 data/
│   └── sample_data.csv    # 5,000-row sample for live demo
│
├── 📊 outputs/csv_for_tableau/
│   ├── 01_pm_overview.csv
│   ├── 02_anomaly_dashboard.csv
│   ├── 03_maintenance_alerts.csv
│   ├── 04_historical_risk.csv
│   └── post_maintenance_comparison.csv
│
├── 📄 docs/
│   ├── Research_Paper_Final.docx
│   └── Executive_Summary_Government.docx
│
├── requirements.txt
└── README.md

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
| Dataset | Thales Group Manufacturing (100K rows) |

---

## 📁 Dataset — Thales Group Manufacturing

| Field | Description |
|-------|-------------|
| Temperature_C | Machine operating temperature |
| Vibration_Hz | Mechanical vibration frequency |
| Power_Consumption_kW | Electrical power draw |
| Network_Latency_ms | 🌐 6G network round-trip latency |
| Packet_Loss_% | 🌐 6G network packet loss rate |
| Error_Rate_% | Process error rate |
| Production_Speed_units_per_hr | Units produced per hour |
| Quality_Control_Defect_Rate_% | Output defect percentage |
| Predictive_Maintenance_Score | Manufacturer health score |
| Operation_Mode | Active / Idle / Maintenance |

> 🌐 6G network metrics used as **independent early-warning signals** alongside physical sensors

---

## 📊 Dashboard Modules

| Module | Visualisation | Use Case |
|--------|--------------|----------|
| 1️⃣ PM Overview | Bar chart + pie chart | Fleet-wide risk triage |
| 2️⃣ Anomaly Dashboard | Line chart + sensor deviations | Per-machine monitoring |
| 3️⃣ Maintenance Alert Panel | Sortable table | Inspection prioritisation |
| 4️⃣ Historical Risk Analysis | Rolling avg + before/after | Maintenance validation |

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

> App uses `data/sample_data.csv` automatically if full dataset is not present.

---

## 📄 Research Output

| Document | Description |
|----------|-------------|
| Research_Paper_Final.docx | 10-section academic paper |
| Executive_Summary_Government.docx | 1-page government policy brief |

Both available in the `/docs` folder.

---

## 👩‍💻 Author

**Riya Rastogi** | Data Science & Machine Learning Research | June 2026

---

## 📜 License

MIT License
