import streamlit as st
import login
import register
import buy_sell
from db import init_db

# Initialize database
init_db()

# Page routing
if "page" not in st.session_state:
    st.session_state["page"] = "login"

if st.session_state["page"] == "login":
    login.login_page()
elif st.session_state["page"] == "register":
    register.register_page()
elif st.session_state["page"] == "dashboard":
    buy_sell.dashboard()

# Sidebar navigation
st.sidebar.title("Navigation")
if st.sidebar.button("Go to Login"):
    st.session_state["page"] = "login"
    st.rerun()
if st.sidebar.button("Go to Register"):
    st.session_state["page"] = "register"
    st.rerun()
