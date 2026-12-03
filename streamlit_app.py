from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Veronica ♥ Tyrell · 520天", page_icon="❤️", layout="centered")
st.markdown("""
<style>
.stApp { background: #fff6f8; }
[data-testid="stHeader"] { background: transparent; }
.block-container { padding: 0 0 1rem; max-width: 720px; }
iframe { display: block; border: 0; }
</style>
""", unsafe_allow_html=True)
components.html(Path(__file__).with_name("heart.html").read_text(encoding="utf-8"), height=760, scrolling=False)
