import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def dashboard():
    # Redirect if not logged in
    if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
        st.error("You must log in first.")
        return

    st.title("Welcome to the Dashboard!")
    st.write(f"Hello, {st.session_state.get('username', 'User')}!")

    if st.button("Logout"):
        st.session_state.clear()
        st.session_state["page"] = "login"
        st.rerun()

    # Ensure session state variables exist
    if "balance" not in st.session_state:
        st.session_state["balance"] = 1000
    if "portfolio" not in st.session_state:
        st.session_state["portfolio"] = 0
    if "transactions" not in st.session_state:
        st.session_state["transactions"] = []

    # Stock data generation
    np.random.seed(42)
    data = pd.DataFrame({
        'Price': np.cumsum(np.random.randn(100)) + 100
    })

    # Buy function
    def buy(quantity, price):
        cost = quantity * price
        if st.session_state["balance"] >= cost:
            st.session_state["balance"] -= cost
            st.session_state["portfolio"] += quantity
            st.session_state["transactions"].append(("BUY", quantity, price))
        else:
            st.error("Insufficient balance!")

    # Sell function
    def sell(quantity, price):
        if st.session_state["portfolio"] >= quantity:
            revenue = quantity * price
            st.session_state["balance"] += revenue
            st.session_state["portfolio"] -= quantity
            st.session_state["transactions"].append(("SELL", quantity, price))
        else:
            st.error("Not enough stocks to sell!")

    # Chart
    st.subheader("Stock Price Chart")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(data['Price'], label='Price', color='blue')
    ax.legend()
    st.pyplot(fig)

    # Buy/Sell Buttons
    col1, col2 = st.columns(2)
    quantity = st.number_input("Enter Quantity", min_value=1, value=1)

    if col1.button("Buy Stock"):
        buy(quantity, data['Price'].iloc[-1])
        st.success(f"Bought {quantity} shares at {data['Price'].iloc[-1]:.2f}")

    if col2.button("Sell Stock"):
        sell(quantity, data['Price'].iloc[-1])
        st.success(f"Sold {quantity} shares at {data['Price'].iloc[-1]:.2f}")

    # Portfolio Summary
    st.subheader("Portfolio & Transactions")
    st.write(f"Portfolio Holdings: {st.session_state['portfolio']} shares")
    st.write(f"Available Balance: ${st.session_state['balance']:.2f}")

    # Display Transactions
    if st.session_state["transactions"]:
        transaction_df = pd.DataFrame(st.session_state["transactions"], columns=["Type", "Quantity", "Price"])
        st.table(transaction_df)
