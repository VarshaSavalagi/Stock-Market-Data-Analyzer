import pandas as pd


def clean_stock_data(df):

    print("\nCleaning stock dataset...\n")

    df.dropna(inplace=True)

    df.drop_duplicates(inplace=True)

    df['Date'] = pd.to_datetime(df['Date'])

    print("Dataset cleaned successfully!")

    return df