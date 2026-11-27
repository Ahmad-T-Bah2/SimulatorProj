from loads.data_loader import load_data

from validators.validation import (
    check_duplicate_rows,
    check_price,
    check_missing_buyers_sellers,
    check_self_trades,
    check_trade_date
)

def main():
    trades = load_data()
    if trades is None:
        return

    check_trade_date(trades)
    check_duplicate_rows(trades)
    check_price(trades)
    check_missing_buyers_sellers(trades)
    check_self_trades(trades)



if __name__ == "__main__":
    main()