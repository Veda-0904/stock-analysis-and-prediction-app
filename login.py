import streamlit as st
import sqlite3
import hashlib


# Function to hash passwords
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Function to authenticate user from database
def authenticate_user(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("SELECT password FROM users WHERE username = ?", (username,))
    stored_password = c.fetchone()
    conn.close()

    if stored_password and stored_password[0] == hash_password(password):
        return True
    return False


# Login Page
def login_page():
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if authenticate_user(username, password):
            st.success(f"Welcome, {username}!")
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.session_state["page"] = "dashboard"
            st.rerun()  # Redirects to the dashboard
        else:
            st.error("Invalid username or password")


# Sidebar navigation to switch to registration
st.sidebar.title("Navigation")
if st.sidebar.button("Go to Register"):
    st.session_state["page"] = "register"
    st.rerun()
