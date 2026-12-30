# AI-Powered Customer Relationship Management (CRM) System

**Course:** Programming for AI Lab  
**Program:** BS Artificial Intelligence – 5th Semester  
**University:** Hamdard University

## Project Overview

This project is an AI-powered Customer Relationship Management (CRM) system developed using Python and Streamlit. It helps organizations manage customer records, monitor customer churn risk, analyze support tickets, and generate personalized customer retention strategies.

The system combines machine learning, natural language processing, data analytics, and Generative AI to support customer relationship management and decision-making.

## Features

### 1. Customer Management
- Browse, search, add, and edit customer records.
- View detailed customer profiles and interaction history.
- Track customer complaints and churn-risk estimates.

### 2. Dashboard and Analytics
- Customer statistics and churn-risk distribution.
- Identify high-risk customers.
- Estimate monthly revenue at risk.
- SHAP-based global feature importance.

### 3. AI Churn Prediction
- XGBoost-based customer churn prediction.
- Individual churn probability estimates.
- SHAP-based explanations of important churn factors.
- Low, medium, and high-risk categorization.

### 4. Support Ticket Management
- Create, view, filter, and close customer complaints.
- TF-IDF and Logistic Regression-based ticket classification.
- Hugging Face RoBERTa-based sentiment analysis.
- Rule-based complaint prioritization.

### 5. AI Retention Agent
- Gemini-powered customer retention strategies.
- Personalized retention plans.
- Customer message generation in English and Roman Urdu.

### 6. What-If Simulator
- Simulate changes in customer contracts and services.
- Test hypothetical monthly-charge discounts.
- Compare churn-risk estimates before and after changes.

### 7. Reports and Recommendations
- Revenue-at-risk analysis.
- Complaint category and sentiment summaries.
- CSV report exports.
- Rule-based customer retention recommendations.

## Application Navigation

The application provides the following main sections:

- **Dashboard:** Overview of customers, churn risk, and business analytics.
- **Customers:** Customer records and profile management.
- **Tickets:** Customer complaints and support ticket analysis.
- **AI Retention Agent:** Personalized AI-generated retention strategies.
- **What-If Simulator:** Simulation of hypothetical customer changes.
- **Reports:** Analytical summaries and downloadable reports.

## Repository Structure

```text
CRM/
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml
├── app/
│   ├── app.py
│   ├── services.py
│   ├── style.py
│   ├── ml/
│   │   ├── __init__.py
│   │   ├── actions.py
│   │   ├── churn.py
│   │   └── tickets.py
│   └── pages/
│       ├── AI_Agent.py
│       └── What_If.py
├── data/
│   ├── crm.db
│   ├── telco.csv
│   └── tickets.csv
├── docs/
│   └── req.md
├── models/
│   └── churn_model.pkl
├── notebooks/
│   └── train_model.ipynb
├── scripts/
│   ├── fix_ui.py
│   ├── redesign.py
│   ├── setup_menu.py
│   └── setup_ui.py
├── load_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** `.streamlit/secrets.toml` is a local configuration file and is excluded from Git version control. It must be created separately when setting up the project.

## Requirements

- Python 3.12 or compatible version
- Git
- pip package manager
- Internet connection for downloading dependencies and using Gemini AI

## Installation and Run

### 1. Clone the Repository

```bash
git clone YOUR_PRIVATE_REPOSITORY_URL
cd CRM
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows CMD:**

```cmd
venv\Scripts\activate.bat
```

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a file named `secrets.toml` inside the `.streamlit` folder.

Add your Gemini API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Replace `YOUR_GEMINI_API_KEY` with a valid Gemini API key.

Never upload API keys or private credentials to GitHub.

### 6. Run the Application

```bash
streamlit run app/app.py
```

The application will open in your default browser.

**Important:** The repository includes the existing `data/crm.db` database. Do not run `python load_data.py` when using the existing database, because the script may recreate or reset its data.

## AI and Machine Learning Components

| Component | Technology | Purpose |
|---|---|---|
| Churn Prediction | XGBoost | Predict customer churn probability |
| Model Explainability | SHAP | Explain important prediction factors |
| Ticket Classification | TF-IDF + Logistic Regression | Categorize support tickets |
| Sentiment Analysis | Hugging Face RoBERTa | Analyze customer sentiment |
| Retention Agent | Google Gemini API | Generate personalized retention strategies |
| Customer Recommendations | Rule-based logic | Suggest retention actions |
| Data Management | SQLite + Pandas | Store and process customer data |
| User Interface | Streamlit | Interactive web application |

## Database

The application uses SQLite for persistent customer relationship management data.

The database stores:
- Customer records
- Support tickets
- Customer interactions

The project repository includes an existing database snapshot so that collaborators can access the available project data after cloning.

## Known Limitations

- Churn predictions are estimates and should not be treated as guaranteed outcomes.
- AI-generated retention strategies may require human review.
- Sentiment analysis and ticket classification depend on the quality of input text.
- Gemini-powered features require a valid API key and internet connectivity.
- Model predictions depend on the quality and representativeness of the training data.

## Future Improvements

- Add more advanced customer segmentation.
- Improve churn prediction through additional feature engineering.
- Introduce automated customer follow-up workflows.
- Improve reporting and visualization.
- Add role-based authentication and access control.

## Team Contributions

This project was developed collaboratively as part of the Programming for AI Lab course.

**Team Members:**
- Insharah Irshad
- Aiman Sarfaraz
- Ashweena [Surname]

## Disclaimer

This project is developed for academic and educational purposes as part of the BS Artificial Intelligence program at Hamdard University. Its predictions and recommendations are intended to support decision-making and do not replace professional business judgment.
