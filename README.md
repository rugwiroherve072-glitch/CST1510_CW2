<div align="center">

# COVIDATA

**CoviTrack monitors COVID-19 cases, deaths and recoveries, allowing users to filter, search, delete and visualise data.**

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Live App](https://cst1510cw2-byg4vcxitl26ccn3jtnyqq.streamlit.app/) · 

<img src="docs/screenshot-dashboard.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

CoviData is a login-protected web app for exploring COVID-19 statistics by country. It is aimed at students and analysts 
who want to compare cases, deaths, recoveries and tests across about 230 countries, chart the results and keep the records up to 
date. The data comes from the disease.sh open API (https://disease.sh/v3/covid-19/countries), which is cleaned with pandas and 
stored in a local SQLite database.
## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – browse, search and sort the records
- **Dashboard page** – headline numbers and charts
- **Manage page** – add, edit and delete records
- **Ask AI page** – ask questions about the data using Groq
- **External data** – country statistics fetched from the disease.sh API

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq (through the openai library) |
| Testing | pytest |
## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

The AI page needs a Groq API key. Copy `.streamlit/secrets.toml.example` to
`.streamlit/secrets.toml` and put your key in it. **Never commit this file.**

```toml
AI_API_KEY = "your-key-here"
```

The rest of the app works without a key.
## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Open the **Chat AI** page to ask questions about the data.

<img src="docs/screenshot-login.png" alt="Login page" width="400"> <img src="docs/screenshot-chat.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py                    # Streamlit entry point (login / home)
├── pages/
│   ├── 1_Data.py              # Browse, search and sort records
│   ├── 2_Dashboard.py         # Metrics and charts
│   ├── 3_Manage.py            # Add, edit and delete records
│   └── 4_Ask_AI.py            # AI question page
├── app_model/
│   ├── db.py                  # Database connection
│   ├── schema.py              # Table definitions
│   ├── users.py               # Registration and login
│   ├── records.py             # CRUD functions for records
│   ├── session.py             # Login state helpers
│   ├── ai.py                  # AI client and prompts
│   └── ui.py                  # Shared styling
├── DATA/                      # raw.csv (the database file is not committed)
├── fetch_data.py              # Downloads data from the API
├── load_data.py               # Loads the CSV into SQLite
├── test_app.py                # pytest tests
├── .streamlit/
│   └── secrets.toml.example   # Template for the API key
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Deployment (optional)

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

*If you do not deploy, delete this section and the Live App link above.*

## Author

**Habimana Rugwiro Herve** . M01151370 .[GitHub repository](https://github.com/rugwiroherve072-glitch/CST1510_CW2)

## Acknowledgements

- **Data:** COVID-19 country statistics from the [disease.sh Open Disease Data API](https://disease.sh/v3/covid-19/countries) 
- **Libraries:** [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)
- **Generative AI:** *to create my user interface ."*