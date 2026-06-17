import streamlit as st
from db import register_user

def register_page():
    st.subheader("Register")
    new_username = st.text_input("Username")
    new_password = st.text_input("Password", type="password", key="register_pass")

    if st.button("Register"):
        if register_user(new_username, new_password):
            st.success("Registration successful! You can now log in.")
            st.session_state["page"] = "login"
            st.rerun()
        else:
            st.error("Username already taken.")
