"""Optional Streamlit entry point for the prebuilt dashboard."""
from pathlib import Path
import streamlit as st
from typography import manrope_css

st.set_page_config(page_title="River Atlas", layout="wide", initial_sidebar_state="collapsed")
st.html("<style>" + manrope_css() + """
.stApp, .stApp :is(p,h1,h2,h3,h4,h5,h6,label,button,input,select,textarea,code,pre) {
    font-family: 'Manrope', sans-serif !important;
}
</style>""")
page = Path(__file__).with_name("index.html")
if page.exists():
    st.iframe(page, height=1180, alt="Water quality explorer")
else:
    st.error("Run python build.py first to generate index.html.")
