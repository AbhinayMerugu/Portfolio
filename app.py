from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Abhinay Merugu",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's own page chrome so only the portfolio shows, full screen.
st.markdown(
    """
    <style>
      #MainMenu, header, footer,
      [data-testid="stToolbar"], [data-testid="stDecoration"],
      [data-testid="stStatusWidget"] { display: none !important; }
      .stApp { background: #151513; }
      .block-container { padding: 0 !important; max-width: 100% !important; }
      iframe { width: 100%; height: 100vh !important; border: 0; display: block; }
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=True)
