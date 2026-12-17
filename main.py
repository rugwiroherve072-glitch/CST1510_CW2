import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.ui import apply_theme
from app_model.users import get_user, login_user, register_user
from app_model.records import ensure_records, get_all_records



st.set_page_config(page_title="CoviData", layout="wide")
apply_theme()
init_session()

conn = connect_database()
create_user_table(conn)
...
conn = connect_database()
ensure_records(conn)
df = get_all_records(conn)
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"


def password_problems(password):
    """Return the rules the password does not meet (empty list = strong)."""
    problems = []
    if len(password) < 10:
        problems.append("at least 10 characters")
    if not any(c.islower() for c in password):
        problems.append("a lowercase letter")
    if not any(c.isupper() for c in password):
        problems.append("an uppercase letter")
    if not any(c.isdigit() for c in password):
        problems.append("a number")
    if not any(c in SYMBOLS for c in password):
        problems.append("a symbol such as ! @ # $")
    return problems


if st.session_state["logged_in"]:
    username = st.session_state["username"]  
    role = st.session_state["role"]

    top_left, top_right = st.columns([5, 1])
    top_left.subheader(f"Welcome, {username}")
    top_left.caption(f"Role: {role}")
    if top_right.button("Log out"):
        log_out()
        st.rerun()

    st.divider()

    try:
        df = get_all_records(conn)
    except Exception:          # the records table does not exist yet
        df = None

    if df is None or df.empty:
        st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    else:
        total_cases = int(df["cases"].sum())
        total_deaths = int(df["deaths"].sum())
        rate = total_deaths / total_cases * 100 if total_cases else 0
        m1, m2, m3 = st.columns(3)
        m1.metric("Total cases", f"{total_cases:,}")
        m2.metric("Total deaths", f"{total_deaths:,}")
        m3.metric("Deaths per 100 cases", f"{rate:.2f}")

    st.divider()

    for path, name, text in [
        ("pages/1_Data.py", "Data", "Browse, search and sort the records."),
        ("pages/2_Dashboard.py", "Dashboard", "Charts and headline numbers."),
        ("pages/3_Manage.py", "Manage", "Add, edit or delete rows."),
        ("pages/4_Ask_AI.py", "Ask AI", "Ask questions about the data."),
    ]:
        left, right = st.columns([1, 3])
        left.page_link(path, label=name)
        right.write(text)
        st.divider()

else:
    intro, form = st.columns([3, 2], gap="large")

    with intro:
        st.title("CoviData")
        st.write(
            "Country-level COVID-19 statistics from disease.sh: cases, deaths, "
            "recoveries and tests. Log in to browse the data, chart it and manage records."
        )

    with form:
        login_tab, register_tab = st.tabs(["Log in", "Register"])

        with login_tab:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Log in")
            if submitted:
                ok, message = login_user(conn, username, password)
                if ok:
                    user = get_user(conn, username.strip())
                    log_in(user[1], user[3])      # the username and role stored in the database
                    st.rerun()
                else:
                    st.error(message)

        with register_tab:
            new_name = st.text_input("Choose a username", key="reg_name")
            new_password = st.text_input("Choose a password", type="password", key="reg_pw")

            missing = password_problems(new_password)
            if new_password:
                if missing:
                    level = "Medium" if len(missing) <= 2 else "Weak"
                    st.warning(f"{level}: not strong enough yet")
                    st.caption("Still needed: " + ", ".join(missing))
                else:
                    st.success("Strong password")

            confirm = st.text_input("Confirm password", type="password", key="reg_confirm")

            if st.button("Register"):
                if missing:
                    st.error("Please choose a stronger password.")
                elif new_password != confirm:
                    st.error("The two passwords do not match.")
                else:
                    ok, message = register_user(conn, new_name, new_password)
                    if ok:
                        st.success(message)
                    else:
                        st.error(message)

conn.close()