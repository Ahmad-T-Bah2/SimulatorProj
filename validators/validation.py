import pandas as pd
from loads.data_loader import load_data
from datetime import datetime
import logging


def validate_data(trades):
    results = {
        "instrument_type": check_instrument_type(trades),
        "trade_id": check_trade_id(trades),
        "duplicate_rows": check_duplicate_rows(trades),
        "price": check_price(trades),
        "missing_parties": check_missing_buyers_sellers(trades),
        "self_trades": check_self_trades(trades),
        "trade_date": check_trade_date(trades),
        "instrument_id": check_instrument_id(trades),
        "quantity": check_quantity(trades),
        "duplicate_trade_ids": check_duplicate_trade_ids(trades)
    }

    return results

def check_instrument_type(trades):
    valid_types = ["Equity", "ETF", "Bond"]

    invalid_type = ~trades["instrument_type"].isin(valid_types)

    log_issues(trades, invalid_type, "Invalid or missing instrument type ")

    return invalid_type

def check_trade_id(trades):
    invalid_trade_id = ~trades["trade_id"].astype("string").str.fullmatch(
        r"TRD-[0-9A-Fa-f]{10}", na=False
    )

    log_issues(trades, invalid_trade_id, "Invalid Trade ID")
    misses = check_missing_values(trades, "trade_id")

    return invalid_trade_id, misses

def check_duplicate_trade_ids(trades):
    trade_ids = trades["trade_id"]

    duplicate_ids = (
        trade_ids.notnull() &
        (trade_ids != "") &
        trade_ids.duplicated(keep=False)
    )

    log_issues(trades,duplicate_ids, "Duplicate trade ID. ID is being reused.",
        logging.WARNING
    )

    return duplicate_ids

def check_duplicate_rows(trades):
    duplicate_rows = trades.duplicated()

    log_issues(trades, duplicate_rows, "Duplicate rows, Repeated information")

    return duplicate_rows


def check_price(trades):
    price = pd.to_numeric(trades["price"], errors="coerce")

    negative_prices = price < 0

    # Range Check
    range_checker = (
    ((price >= 0) & (price < 10)) | (price > 500)) & price.notna()

    log_issues(trades, negative_prices, "Price is negative, Invalid")
    log_issues(trades, range_checker, "Price is out of range, Invalid")
    missing = check_missing_values(trades, "price")

    return negative_prices, range_checker, missing

def check_missing_buyers_sellers(trades):

    missing_buyer = check_missing_values(trades, "buyer")
    missing_seller = check_missing_values(trades, "seller")


    return missing_buyer, missing_seller


def check_self_trades(trades):
    self_trades = (trades["buyer"].notnull() &
        trades["seller"].notnull() &
        (trades["buyer"] == trades["seller"])
        )

    log_issues(trades, self_trades, "Buyer and seller are the same")
    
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

    log_issues(trades, trades.index.isin(invalid_dates), "Invalid date format.",
    logging.WARNING
    )

    log_issues( trades, trades.index.isin(ambiguous_dates),"Ambiguous date.",
    logging.WARNING
    )

    log_issues(trades, trades.index.isin(out_of_range),"Trade date outside allowed range.")

    return invalid_dates, ambiguous_dates ,out_of_range


def check_instrument_id(trades):
    file_path = "data/meridian_reference_data.csv"
        
    reference_data = load_data(file_path)

    valid_ids = reference_data["instrument_id"].dropna()

    invalid_ids = (
        trades["instrument_id"].isnull() |
        (trades["instrument_id"].astype("string").str.strip() == "") |
        ~trades["instrument_id"].isin(valid_ids)
    )

    log_issues(trades, invalid_ids, "Instrument ID missing or not in reference")

    return invalid_ids

def check_quantity(trades):
    quantity = pd.to_numeric(trades["quantity"], errors="coerce")

    invalid_format = quantity.isnull() & trades["quantity"].notnull()

    non_integer = quantity.notnull() & (quantity % 1 != 0)

    out_of_range = quantity.notnull() & (
        (quantity < 100) | (quantity > 50000)
    )

    missing = check_missing_values(trades, "quantity")
    log_issues(trades, invalid_format, "Invalid quantity format")
    log_issues(trades, non_integer, "Non-integer quantiies")
    log_issues(trades, out_of_range, "Quantity out of range ")

    return invalid_format, non_integer, out_of_range, missing

def check_missing_values(trades, column):
    missing = trades[column].isnull() | (
        trades[column].astype("string").str.strip() == ""
    )

    log_issues(trades, missing, f"Missing or blank value in {column}.")
    return missing

    
def log_issues(trades, issue_mask, issue, level=logging.ERROR):
    for index in trades.index[issue_mask]:
        logging.log(
            level,
            "Line: %s | Trade ID: %s | Issue: %s",
            index + 2,
            trades.loc[index, "trade_id"],
            issue
        )
