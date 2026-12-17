import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=Source+Serif+4:wght@500;600&display=swap');

.stApp { font-family: 'IBM Plex Sans', sans-serif; }
h1, h2, h3 {
    font-family: 'Source Serif 4', serif;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: #16232E;
}
.block-container { max-width: 1200px; padding-top: 2.5rem; }

[data-testid="stMetricValue"] { font-family: 'Source Serif 4', serif; font-size: 2.1rem; }
[data-testid="stMetricLabel"] { color: #4A5B68; }

.stButton > button, [data-testid="stFormSubmitButton"] > button {
    border-radius: 3px;
    border: 1px solid #1D5C7A;
    font-weight: 500;
}
[data-testid="stSidebar"] { border-right: 1px solid #D5DEE5; }
hr { border-color: #D5DEE5; }
</style>
"""


def apply_theme():
    """Call once at the top of every page, right after st.set_page_config."""
    st.markdown(CSS, unsafe_allow_html=True)


def page_header(title, subtitle=""):
    st.title(title)
    if subtitle:
        st.caption(subtitle)