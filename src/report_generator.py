def generate_report(
    ticker,
    start_date,
    end_date,
    highest_price,
    lowest_price,
    avg_return,
    volatility
):

    report = f"""
====================================
 STOCK MARKET ANALYSIS REPORT
====================================

Ticker Symbol:
{ticker}

Analysis Period:
{start_date} to {end_date}

Highest Price:
{highest_price:.2f}

Lowest Price:
{lowest_price:.2f}

Average Daily Return:
{avg_return:.5f}

Volatility:
{volatility:.5f}

====================================
DISCLAIMER:
Educational Project Only.
Not Financial Advice.
====================================
"""

    return report