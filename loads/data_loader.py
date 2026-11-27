import pandas as pd

def load_data():
    file_path = "data/meridian_trades_small.csv"

    try:
        trades = pd.read_csv(file_path)
        print(f"Loaded {len(trades)} trade records.")
        return trades

    except FileNotFoundError:
        print("Error: CSV file not found.")
    except pd.errors.EmptyDataError:
        print("Error: CSV file is empty.")
    except pd.errors.ParserError:
        print("Error: Could not read the CSV file.")

    return None