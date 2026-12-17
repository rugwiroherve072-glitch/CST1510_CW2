# CoviData

CoviData is a login-protected Streamlit app for exploring COVID-19 statistics by country. It loads data from the disease.sh countries API into a CSV file and SQLite database, then lets registered users search, filter, chart, add, edit, and delete records.

**Configured deployment:** [Open CoviData](https://cst1510cw2-byg4vcxitl26ccn3jtnyqq.streamlit.app/)

## Features

- Register and log in with passwords stored as bcrypt hashes.
- Browse and search country records, and view dashboard metrics and charts.
- Create, update, and delete records in SQLite using parameterized SQL values.
- Ask questions about a summary of the dataset using the optional AI page.

## Requirements

- Python 3.11 or later
- Git
- An AI API key only if you want to use the Ask AI page

## Install and run

```bash
git clone https://github.com/rugwiroherve072-glitch/CST1510_CW2.git
cd CST1510_CW2
python -m venv .venv
```

Activate the virtual environment, then install the packages:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

```bash
# macOS or Linux
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Start the app:

```bash
streamlit run main.py
```

The repository includes `DATA/raw.csv`. On startup, the app initializes its SQLite database from that CSV when the records table is not present. To refresh the CSV from the disease.sh API and reload the database, run:

```bash
python fetch_data.py
python load_data.py
```

The API fetch requires an internet connection. You can also run `python load_data.py` to import the existing CSV without fetching new data.

## Optional AI setup

The rest of the app works without an AI key. To enable Ask AI, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key:

```toml
AI_API_KEY = "your-key-here"
```

The app also reads `AI_API_KEY` from the environment. For Streamlit Community Cloud, add the same key under the app's **Settings → Secrets**. Never commit a real key; `.streamlit/secrets.toml` is ignored by Git.

## Tests

Run the project tests with:

```bash
python -m pytest -q tests
```

The test suite covers registration and login, duplicate accounts, password hashing, record create/update/delete and search, rejecting unknown columns, AI summary generation, and AI responses with a fake client or without an API key. The AI tests do not make a network request.

## Project structure

```text
CST1510_CW2/
├── main.py                 # App entry point, registration, login and home page
├── pages/                  # Data, dashboard, record management and AI pages
├── app_model/              # Database, schema, authentication, records, AI and UI helpers
├── DATA/raw.csv            # Country statistics used to initialize the database
├── fetch_data.py           # Fetch and clean data from disease.sh
├── load_data.py            # Load CSV records into SQLite
├── tests/test_project.py   # Automated tests
├── requirements.txt        # Python dependencies
└── .streamlit/             # Example Streamlit secrets configuration
```

## Security notes

- Passwords are hashed with bcrypt; the plain-text password is not saved in the users table.
- SQL values use placeholders. Dynamic column names are checked against the table schema before use.
- Data pages call a login guard before showing protected content.
- Keep API keys in local Streamlit secrets or the deployment's secret settings, not in source code.

## Coursework materials

The coursework submission also requires a technical report and a 9–11 minute demonstration and code walkthrough video. These are submitted separately through Moodle; they are not included in this repository. The video must show your face and voice and explain the flow of your own code. If you used GenAI, acknowledge its contribution and make sure you can explain the code yourself.

## Data and acknowledgements

Country statistics are sourced from the [disease.sh COVID-19 API](https://disease.sh/v3/covid-19/countries). The app uses Streamlit, pandas, SQLite, bcrypt, and the OpenAI-compatible Python client to connect to Groq for the optional AI feature.

## Author

Habimana Rugwiro Herve · [GitHub repository](https://github.com/rugwiroherve072-glitch/CST1510_CW2)
