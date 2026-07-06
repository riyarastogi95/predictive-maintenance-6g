# 🏭 Predictive Maintenance & Anomaly Detection
## Using 6G-Enabled Smart Manufacturing Sensor Data

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Live_App-red?logo=streamlit)
![ScikitLearn](https://img.shields.io/badge/Scikit--Learn-Isolation_Forest-orange)
![Tableau](https://img.shields.io/badge/Tableau-Dashboard-blue)
![License](https://img.shields.io/badge/License-MIT-green)

> **An end-to-end AI system that detects anomalous machine behaviour before failure occurs — using unsupervised machine learning on 100,000 sensor readings from 50 machines across 69 days.**

---

## 📌 Key Results

| Metric | Value |
|--------|-------|
| Total records analysed | 100,000 |
| Machines monitored | 50 |
| Observation period | 69 days |
| Anomalous records detected | 5,000 (5.0%) |
| High Risk records | 2,174 (2.17%) |
| Rapid Escalation events | 15,863 |
| Average Anomaly Score | 39.13 / 100 |
| Highest-risk machine | Machine_007 |

---

## 🧠 What This System Does

Traditional maintenance systems wait for a sensor to cross a fixed threshold — by which point failure has already started. This system learns what **normal looks like for each machine in each operating mode** and flags deviations before they become failures.

### PipelineRaw Sensor Data (100K rows, 14 features)
↓
Feature Engineering (15 features)
↓
Isolation Forest — per Operation Mode
↓
Anomaly Score (0–100) + Risk Level
↓
Rapid Escalation Flagging
↓
Streamlit Dashboard + Tableau Dashboard
---

## 🗂️ Project Structure predictive-maintenance-6g/
├── notebooks/          # 4 Jupyter notebooks (EDA → modeling → analysis)
├── src/                # Python modules (features, modeling, risk, loader)
├── app/                # Streamlit dashboard
├── data/               # sample_data.csv for live demo
├── outputs/            # Tableau CSVs
├── docs/               # Research paper + Executive summary
└── requirements.txt ---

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

## ⚙️ Tech Stack

| Layer | Technology |
|-------|------------|
| ML Model | Scikit-Learn Isolation Forest |
| Web Dashboard | Streamlit |
| Analytics | Tableau Public |
| Notebooks | Jupyter |
| Dataset | Thales Group Manufacturing (100K rows) |

---

## 👩‍💻 Author
**Riya Rastogi** | Data Science & Machine Learning | June 2025

## 📜 License
MIT License
