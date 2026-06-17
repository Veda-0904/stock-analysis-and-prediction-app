import streamlit as st

def redirect_to_dashboard():
    st.session_state["page"] = "dashboard"
    st.rerun()
