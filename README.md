# AI-Powered CRM for Small Businesses

An AI course project by Insharah Irshad, Aiman Sarfaraz and Ashweena Khurram.

## Features
- Churn risk prediction (XGBoost) with SHAP explanations
- Support ticket category, sentiment and priority detection
- Suggested actions, What-If simulator and revenue at risk
- AI Retention Agent (Google Gemini)
- Dashboard and reports

## Setup
Needs Python 3.12 or newer.

    git clone https://github.com/insharah-irshad/AI_powered_CRM_P4AI_Lab.git
    cd AI_powered_CRM_P4AI_Lab
    python -m pip install -r requirements.txt
    python load_data.py
    python -m streamlit run app/app.py

The sentiment model downloads on first use (about 500 MB).

## AI Agent key
Create `.streamlit/secrets.toml` with:

    GEMINI_API_KEY = "your-key"

Never commit this file.

## Limitations
- Public Telco dataset and sample ticket data
- English sentiment model
- Predictions are estimates, not guarantees
- The AI Agent needs internet; use sample data only
