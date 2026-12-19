"""Senzer Time — local Streamlit shell that shows the same UI as the phone site."""

from pathlib import Path
from textwrap import dedent

import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
ASSETS = ROOT / "assets"
LOGO_PATH = ASSETS / "senzer_time_logo.png"
INDEX_PATH = DOCS / "index.html"

st.set_page_config(
    page_title="Senzer Time",
    page_icon=str(LOGO_PATH) if LOGO_PATH.is_file() else "🕒",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    dedent(
        """
        <style>
          #MainMenu, footer, header,
          [data-testid="stToolbar"],
          [data-testid="stDecoration"],
          [data-testid="stStatusWidget"],
          [data-testid="stHeader"],
          [data-testid="stSidebarCollapsedControl"],
          .stDeployButton,
          div[data-testid="stToolbarActions"] {
            display: none !important;
            visibility: hidden !important;
          }
          .stApp,
          [data-testid="stAppViewContainer"],
          section.main {
            background: #050508 !important;
          }
          .block-container {
            padding: 0 !important;
            max-width: 100% !important;
          }
          iframe {
            background: #050508;
          }
        </style>
        """
    ).strip(),
    unsafe_allow_html=True,
)

html = INDEX_PATH.read_text(encoding="utf-8")
components.html(html, height=1400, scrolling=True)
