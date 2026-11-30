
import os
import pandas as pd
from validators.validation import validate_data
from datetime import datetime

def format_date(value):
    if pd.isna(value):
        return value

    date_formats = [
        "%Y-%m-%d",
        "%Y.%m.%d",
        "%d/%m/%Y",
        "%m-%d-%Y"
    ]

    for date_format in date_formats:
        try:
            parsed_date = datetime.strptime(
                str(value).strip(), date_format
            )
            return parsed_date.strftime("%Y-%m-%d")
        except ValueError:
            continue

    return value


def create_clean_output(trades):
    results = validate_data(trades)

    # Start by assuming every row is valid
    invalid_rows = pd.Series(False, index=trades.index)

    # Collect ERROR-level validation results
    error_checks = [
        results["instrument_type"],
        results["duplicate_rows"],
        results["self_trades"],
        results["instrument_id"]
    ]

    # Trade ID returns two Boolean Series
    error_checks.extend(results["trade_id"])

    # Price returns three results for now:
    # negative price, out of range, and missing price
    error_checks.extend(results["price"])

    # Missing buyer and seller
    error_checks.extend(results["missing_parties"])

    # Quantity validation results
    error_checks.extend(results["quantity"])

    # Trade dates: only out-of-range dates are ERROR-level
    out_of_range = results["trade_date"][2]
    date_mask = pd.Series(
        trades.index.isin(out_of_range),
        index=trades.index
    )
    error_checks.append(date_mask)

    # Combine all ERROR results
    for check in error_checks:
        invalid_rows = invalid_rows | check

    # Keep rows that did not fail an ERROR check
    clean_trades = trades.loc[~invalid_rows].copy()

    clean_trades["trade_date"] = (
        clean_trades["trade_date"].apply(format_date)
    )
    
    # Standardize dates in the remaining records
    clean_trades.to_csv("output/clean_trades.csv", index=False)


    print(f"Original records: {len(trades)}")
    print(f"Removed records: {invalid_rows.sum()}")
    print(f"Clean records: {len(clean_trades)}")

    return clean_trades
