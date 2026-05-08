import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt


st.title(
    "Stock Market Data Analyzer"
)

ticker = st.text_input(
    "Enter Stock Ticker Symbol",
    "AAPL"
)

data = yf.download(
    ticker,
    start="2022-01-01",
    end="2025-01-01"
)

st.subheader("Dataset Preview")

st.write(data.tail())

fig, ax = plt.subplots(
    figsize=(14, 6)
)

ax.plot(
    data.index,
    data['Close']
)

ax.set_title(
    f"{ticker} Closing Price"
)

ax.set_xlabel("Date")

ax.set_ylabel("Price")

st.pyplot(fig)