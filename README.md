🛡️ FraudShield — AI Powered Fraud Detection Dashboard

FraudShield is an end-to-end fraud detection dashboard built using Python, Streamlit, Machine Learning, and interactive data visualization tools.  
The system analyzes uploaded transaction datasets in real time and detects potentially fraudulent activities using either a trained ML model or statistical anomaly detection techniques.

This project was built as a hands-on Data Analytics + Machine Learning project focused on:
- Fraud Detection
- Risk Analysis
- Data Visualization
- Real-Time Dashboarding
- Predictive Analytics

Users can upload any transaction dataset in CSV format and instantly generate fraud predictions, risk scores, KPI metrics, analytics charts, and downloadable fraud reports.

Live App Demo:-
https://fraudshield-command-center.streamlit.app

📸 Platform Preview:-

- Live Intelligence & Risk Command Center
<img width="1710" height="1072" alt="Image1 FD" src="https://github.com/user-attachments/assets/176fc079-ba9d-4d30-8964-fcf01026b116" />

- Transaction Intelligence & Behavioral Insights
<img width="1709" height="989" alt="Image2 FD" src="https://github.com/user-attachments/assets/f376dadd-b7ae-49ac-a2a2-430c8402d202" />

- End-to-End Transaction Overview
<img width="1710" height="782" alt="Image3  FD" src="https://github.com/user-attachments/assets/4d923981-3f4d-4b7f-a160-7d2d46b89945" />

Features:-
- Upload custom transaction datasets (.csv)
- Machine Learning fraud prediction
- Interactive dashboard with Plotly charts
- Real-time fraud detection metrics
- Risk scoring & anomaly analysis
- Downloadable fraud reports
- Modern cybersecurity-themed UI
- Deployed using Streamlit Cloud

Tech Stack:-
- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Scikit-learn
- Joblib

Supported Dataset Format:-
The dashboard works best with datasets containing:
- `V1–V28`
- `Amount`
- `Time`

Example:-
Kaggle Credit Card Fraud Detection Dataset
Users can also upload similar transaction datasets of their choice in CSV format.

Run Locally:-

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
