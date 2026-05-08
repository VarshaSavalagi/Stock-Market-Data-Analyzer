import matplotlib.pyplot as plt
import seaborn as sns


def closing_price_chart(df, ticker):

    plt.figure(figsize=(14, 6))

    plt.plot(
        df['Date'],
        df['Close'],
        label='Closing Price'
    )

    plt.title(f"{ticker} Closing Price Trend")

    plt.xlabel("Date")

    plt.ylabel("Price")

    plt.legend()

    file_path = f"images/{ticker}_closing_price.png"

    plt.savefig(file_path)

    plt.show()

    print(f"\nChart saved at {file_path}")


def moving_average_chart(df, ticker):

    plt.figure(figsize=(14, 6))

    plt.plot(
        df['Date'],
        df['Close'],
        label='Close Price'
    )

    plt.plot(
        df['Date'],
        df['SMA20'],
        label='SMA20'
    )

    plt.plot(
        df['Date'],
        df['SMA50'],
        label='SMA50'
    )

    plt.title(f"{ticker} Moving Average Analysis")

    plt.xlabel("Date")

    plt.ylabel("Price")

    plt.legend()

    file_path = f"images/{ticker}_moving_average.png"

    plt.savefig(file_path)

    plt.show()

    print(f"\nChart saved at {file_path}")


def return_distribution_chart(df, ticker):

    plt.figure(figsize=(12, 5))

    sns.histplot(
        df['Daily Return'].dropna(),
        bins=50
    )

    plt.title(f"{ticker} Daily Return Distribution")

    file_path = f"images/{ticker}_return_distribution.png"

    plt.savefig(file_path)

    plt.show()

    print(f"\nChart saved at {file_path}")