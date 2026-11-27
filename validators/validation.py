import pandas as pd
from datetime import datetime

def check_duplicate_rows(trades):
    duplicate_rows = trades.duplicated().sum()

    print("Duplicate records:", duplicate_rows)

    return duplicate_rows


def check_price(trades):
    price = pd.to_numeric(trades["price"], errors="coerce")

    negative_prices = price < 0

    # Range Check
    range_checker = (
        (price < 10) |
        (price > 500)
    ) & price.notna()

    print("Negative prices:", negative_prices.sum())
    print("Outside range:", range_checker.sum())

    return negative_prices, range_checker

def check_missing_buyers_sellers(trades):
    missing_buyers = trades[trades["buyer"].isnull()]
    missing_sellers = trades[trades["seller"].isnull()]

    print("Missing buyers:", len(missing_buyers))
    print("Missing sellers:", len(missing_sellers))

    return missing_buyers, missing_sellers


def check_self_trades(trades):
    self_trades = trades[
        trades["buyer"].notnull() &
        trades["seller"].notnull() &
        (trades["buyer"] == trades["seller"])
    ]
    print("Self-trades:", len(self_trades))

    return self_trades


def check_trade_date(trades):
    valid_formats = [
        "%Y-%m-%d",
        "%Y.%m.%d",
        "%d/%m/%Y",
        "%m-%d-%Y"
    ]

    start_date = datetime(2025, 1, 1).date()
    end_date = datetime(2026, 6, 30).date()

    invalid_dates = []
    ambiguous_dates = []
    out_of_range = []

    for index, value in trades["trade_date"].items():
        date_text = str(value).strip()
        parsed_date = None
        date_format = None

        for fmt in valid_formats:
            try:
                parsed_date = datetime.strptime(date_text, fmt).date()
                date_format = fmt
                break
            except ValueError:
                continue

        if parsed_date is None:
            invalid_dates.append(index)
            continue

        if date_format == "%d/%m/%Y" and parsed_date.day <= 12:
            ambiguous_dates.append(index)
            continue

        if parsed_date < start_date or parsed_date > end_date:
            out_of_range.append(index)

    print("Invalid date formats:", len(invalid_dates))
    print("Ambiguous dates:", len(ambiguous_dates))
    print("Dates outside allowed range:", len(out_of_range))

    return invalid_dates, ambiguous_dates, out_of_range

