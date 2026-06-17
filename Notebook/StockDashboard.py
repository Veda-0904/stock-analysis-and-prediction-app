
import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import plotly.express as px
import plotly.graph_objects as go
from alpha_vantage.fundamentaldata import FundamentalData
from stocknews import StockNews



# Define start and end dates for the stock data
start = '2010-01-01'
end = '2025-03-23'

# Set up Streamlit interface
st.title('Stock Trend Prediction')

# Take input for the stock ticker, start date, end date, and chart type from the sidebar
user_input = st.sidebar.text_input('Enter Stock Ticker', 'AAPL')  # Default value is 'AAPL'
start_date = st.sidebar.date_input('Start Date', value=pd.to_datetime('2010-01-01'))  # Default start date
end_date = st.sidebar.date_input('End Date', value=pd.to_datetime('2025-03-23'))  # Default end date
chart_type = st.sidebar.selectbox('Select Chart Type', ['Line Chart', 'Candlestick Chart'])  # Dropdown for chart type

# Download the stock data based on user input
df = yf.download(user_input, start=start_date, end=end_date, auto_adjust=True)

# Flatten the multi-level column names (e.g., ('Close', 'AAPL') -> 'Close')
df.columns = df.columns.get_level_values(0)

# Check if data is available
if df.empty:
    st.error(f"No data found for the stock ticker: {user_input}. Please try another ticker.")
else:
    # --- Line Chart: Display Closing Price over Time ---
    if chart_type == 'Line Chart':
        st.subheader(f"{user_input} Closing Price Line Chart")

        # Make sure 'Close' column exists and plot
        if 'Close' in df.columns:
            fig_line = px.line(df, x=df.index, y='Close', title=f'{user_input} Closing Price over Time')
            fig_line.update_layout(
                xaxis_title="Date",
                yaxis_title="Price "
            )
            st.plotly_chart(fig_line)
        else:
            st.error("No 'Close' column found in the data. Please check the data source.")

    # --- Candlestick Chart ---
    elif chart_type == 'Candlestick Chart':
        st.subheader(f"{user_input} Candlestick Chart")

        # Create a candlestick chart
        fig_candle = go.Figure(data=[go.Candlestick(
            x=df.index,
            open=df['Open'],
            high=df['High'],
            low=df['Low'],
            close=df['Close'],
            name=user_input
        )])

        fig_candle.update_layout(
            title=f'{user_input} Stock Price (Candlestick Chart)',
            xaxis_title='Date',
            yaxis_title='Price (USD)',
            xaxis_rangeslider_visible=False  # Hides range slider if not needed
        )
        st.plotly_chart(fig_candle)

# Tabs
pricing_data, fundamental_data, news = st.tabs(["Pricing Data", "Fundamental Data", "Top 10 News"])

with pricing_data:
    st.header('Price Movements')
    data2 = df
    data2['% Change'] = df['Close'] / df['Close'].shift(1) - 1
    data2.dropna(inplace=True)
    st.write(data2)

    annual_return = data2['% Change'].mean() * 252 * 100
    st.write('Annual Return is ', annual_return, '%')

    stdev = np.std(data2['% Change']) * np.sqrt(252)
    st.write('Standard Deviation is', stdev * 100, '%')

    st.write('Risk Adjusted Return is ', annual_return / (stdev * 100))

with fundamental_data:
    st.header('Fundamental Data')
    # Use user_input as the ticker for fundamental data
  #  key = 'MLUHUYL19V4X2NX0'
    key = "4QJENPU1HCIXDX2N"
    fd = FundamentalData(key, output_format='pandas')

    if user_input:
        # Balance Sheet
        st.subheader('Balance Sheet')
        balance_sheet, meta_data = fd.get_balance_sheet_annual(user_input)
        bs = balance_sheet.T[2:]  # Skip metadata and transposed to make it readable
        bs.columns = list(balance_sheet.T.iloc[0])  # Set proper column names
        st.write(bs)

        # Income Statement
        st.subheader('Income Statement')
        income_statement, meta_data = fd.get_income_statement_annual(user_input)
        is1 = income_statement.T[2:]
        is1.columns = list(income_statement.T.iloc[0])  # Set proper column names
        st.write(is1)

        # Cash Flow Statement
        st.subheader('Cash Flow Statement')
        cash_flow, meta_data = fd.get_cash_flow_annual(user_input)
        cf = cash_flow.T[2:]
        cf.columns = list(cash_flow.T.iloc[0])  # Set proper column names
        st.write(cf)

with news:
    st.header(f'News of {user_input}')
    sn = StockNews(user_input, save_news=False)
    df_news = sn.read_rss()

    for i in range(10):
        st.subheader(f'News {i + 1}')
        st.write(df_news['published'][i])
        st.write(df_news['title'][i])
        st.write(df_news['summary'][i])
        title_sentiment = df_news['sentiment_title'][i]
        st.write(f'Title Sentiment: {title_sentiment}')
        news_sentiment = df_news['sentiment_summary'][i]
        st.write(f'News Sentiment: {news_sentiment}')






