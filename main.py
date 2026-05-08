import os
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter


# =========================================
# CREATE PROJECT FOLDERS
# =========================================

folders = [
    "outputs",
    "images",
    "reports"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)


# =========================================
# USER INPUT
# =========================================

ticker = input(
    "Enter Stock Ticker Symbol: "
).upper()

start_date = "2022-01-01"
end_date = "2025-01-01"


# =========================================
# FETCH STOCK DATA
# =========================================

print("\nFetching stock market data...\n")

df = yf.download(
    ticker,
    start=start_date,
    end=end_date,
    auto_adjust=True
)

print("Data Downloaded Successfully!\n")


# =========================================
# RESET INDEX
# =========================================

df = df.reset_index()


# =========================================
# FIX COLUMN NAMES
# =========================================

df.columns = [
    "Date",
    "Close",
    "High",
    "Low",
    "Open",
    "Volume"
]


# =========================================
# DATA CLEANING
# =========================================

df.dropna(inplace=True)

df.drop_duplicates(inplace=True)


# =========================================
# DAILY RETURN
# =========================================

df["Daily Return (%)"] = (
    df["Close"].pct_change() * 100
)


# =========================================
# MOVING AVERAGES
# =========================================

df["SMA20"] = (
    df["Close"]
    .rolling(window=20)
    .mean()
)

df["SMA50"] = (
    df["Close"]
    .rolling(window=50)
    .mean()
)


# =========================================
# ROUND VALUES
# =========================================

df = df.round(2)


# =========================================
# REMOVE EMPTY ROWS
# =========================================

df = df.dropna(
    subset=["Daily Return (%)"]
)


# =========================================
# SAVE EXCEL TABLE
# =========================================

excel_path = (
    f"outputs/{ticker}_Stock_Market_Analysis.xlsx"
)

df.to_excel(
    excel_path,
    index=False
)

print(f"Excel Table Saved: {excel_path}")


# =========================================
# FORMAT EXCEL FILE
# =========================================

wb = load_workbook(excel_path)

ws = wb.active

ws.title = "Stock Analysis"


# =========================================
# HEADER STYLING
# =========================================

header_fill = PatternFill(
    start_color="1F4E78",
    end_color="1F4E78",
    fill_type="solid"
)

for cell in ws[1]:

    cell.font = Font(
        bold=True,
        color="FFFFFF"
    )

    cell.fill = header_fill


# =========================================
# AUTO COLUMN WIDTH
# =========================================

for column_cells in ws.columns:

    max_length = 0

    column = column_cells[0].column

    for cell in column_cells:

        try:
            if len(str(cell.value)) > max_length:
                max_length = len(str(cell.value))
        except:
            pass

    adjusted_width = max_length + 5

    ws.column_dimensions[
        get_column_letter(column)
    ].width = adjusted_width


# =========================================
# SAVE FORMATTED FILE
# =========================================

wb.save(excel_path)

print("Excel Formatting Applied Successfully!\n")


# =========================================
# VOLATILITY
# =========================================

volatility = round(
    df["Daily Return (%)"].std(),
    2
)


# =========================================
# HIGH & LOW PRICE
# =========================================

highest_price = round(
    df["High"].max(),
    2
)

lowest_price = round(
    df["Low"].min(),
    2
)


# =========================================
# AVERAGE RETURN
# =========================================

average_return = round(
    df["Daily Return (%)"].mean(),
    2
)


# =========================================
# REPORT GENERATION
# =========================================

report = f"""
==================================
 STOCK MARKET ANALYSIS REPORT
==================================

Ticker Symbol:
{ticker}

Analysis Period:
{start_date} to {end_date}

Highest Price:
{highest_price}

Lowest Price:
{lowest_price}

Average Daily Return:
{average_return}%

Volatility:
{volatility}%

==================================
INTERPRETATION
==================================

1. High Volatility:
   Higher Risk

2. Low Volatility:
   Stable Stock

3. SMA20 > SMA50:
   Bullish Trend

4. SMA20 < SMA50:
   Bearish Trend

==================================
DISCLAIMER
Educational Project Only
Not Financial Advice
==================================
"""


# =========================================
# SAVE REPORT
# =========================================

report_path = (
    f"reports/{ticker}_Final_Report.txt"
)

with open(report_path, "w") as file:

    file.write(report)

print(f"Report Saved: {report_path}")


# =========================================
# DISPLAY REPORT
# =========================================

print(report)


# =========================================
# CLOSING PRICE CHART
# =========================================

plt.figure(figsize=(14, 6))

plt.plot(
    df["Date"],
    df["Close"],
    linewidth=2,
    color="blue"
)

plt.title(
    f"{ticker} Closing Price Trend",
    fontsize=16
)

plt.xlabel("Date")

plt.ylabel("Closing Price")

plt.grid(True)

closing_chart = (
    f"images/{ticker}_Closing_Price_Chart.png"
)

plt.savefig(closing_chart)

plt.show()

plt.close()

print(f"Chart Saved: {closing_chart}")


# =========================================
# MOVING AVERAGE CHART
# =========================================

plt.figure(figsize=(14, 6))

plt.plot(
    df["Date"],
    df["Close"],
    label="Close Price",
    linewidth=2
)

plt.plot(
    df["Date"],
    df["SMA20"],
    label="SMA20",
    linewidth=2
)

plt.plot(
    df["Date"],
    df["SMA50"],
    label="SMA50",
    linewidth=2
)

plt.title(
    f"{ticker} Moving Average Analysis",
    fontsize=16
)

plt.xlabel("Date")

plt.ylabel("Price")

plt.legend()

plt.grid(True)

moving_chart = (
    f"images/{ticker}_Moving_Average_Chart.png"
)

plt.savefig(moving_chart)

plt.show()

plt.close()

print(f"Chart Saved: {moving_chart}")


# =========================================
# RETURN DISTRIBUTION CHART
# =========================================

plt.figure(figsize=(12, 5))

sns.histplot(
    df["Daily Return (%)"],
    bins=40,
    color="green"
)

plt.title(
    f"{ticker} Daily Return Distribution",
    fontsize=16
)

returns_chart = (
    f"images/{ticker}_Returns_Distribution_Chart.png"
)

plt.savefig(returns_chart)

plt.show()

plt.close()

print(f"Chart Saved: {returns_chart}")


# =========================================
# OPEN GENERATED FILES
# =========================================

os.startfile(excel_path)

os.startfile("images")

os.startfile("reports")


# =========================================
# FINAL MESSAGE
# =========================================

print("""
==================================
PROJECT EXECUTED SUCCESSFULLY
==================================

Generated Outputs:

✔ Professional Excel Table
✔ Closing Price Chart
✔ Moving Average Chart
✔ Return Distribution Chart
✔ Final Analysis Report

==================================
""")
