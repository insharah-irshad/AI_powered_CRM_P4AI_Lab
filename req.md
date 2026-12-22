# Requirements

## Functional
| ID | Requirement | Owner |
|---|---|---|
| F1 | Add, edit, search, view customers | Ashweena (screen), Insharah (database) |
| F2 | Purchase, call and complaint history | Ashweena (screen), Insharah (database) |
| F3 | Churn score 0 to 1 | Insharah |
| F4 | Top 3 SHAP reasons and overall factors | Insharah |
| F5 | Category: billing, technical, service, general | Aiman |
| F6 | Sentiment: positive, neutral, negative | Aiman |
| F7 | Priority: high, medium, low | Aiman |
| F8 | Suggested actions | Aiman |
| F9 | Dashboard and Churn Analysis | Ashweena |

## Non-functional
- Free tools, runs on one laptop, no internet needed after the models are downloaded once
- Plain English on screen
- Empty search or missing customer shows a message, not a crash

## Software
Python, Git, VS Code or Jupyter.

## requirements.txt (Insharah commits it on day 1)

    pandas
    numpy
    scikit-learn
    xgboost
    shap
    streamlit
    plotly
    transformers
    torch
    joblib

After the first successful install, Insharah pins exact versions.

## Setup (everyone)

    git clone <repo link>
    cd ai-crm
    python -m venv venv
    venv\Scripts\activate          (Mac: source venv/bin/activate)
    pip install -r requirements.txt
    streamlit run app/app.py
