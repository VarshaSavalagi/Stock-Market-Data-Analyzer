import yfinance as yf
import pandas as pd


def fetch_stock_data(ticker, start_date, end_date):

    print(f"\nFetching data for {ticker}...\n")

    df = yf.download(
        ticker,
        start=start_date,
        end=end_date
    )

    df.reset_index(inplace=True)

    return df


def save_stock_data(df, file_path):

    df.to_csv(file_path, index=False)

    print(f"\nData saved successfully at {file_path}")