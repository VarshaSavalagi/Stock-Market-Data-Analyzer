import pandas as pd
import numpy as np


def calculate_daily_returns(df):

    df['Daily Return'] = df['Close'].pct_change()

    return df


def calculate_moving_averages(df):

    df['SMA20'] = df['Close'].rolling(window=20).mean()

    df['SMA50'] = df['Close'].rolling(window=50).mean()

    return df


def calculate_volatility(df):

    volatility = df['Daily Return'].std()

    return volatility


def highest_and_lowest_price(df):

    highest_price = df['High'].max()

    lowest_price = df['Low'].min()

    return highest_price, lowest_price