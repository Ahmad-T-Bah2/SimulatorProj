import argparse
import logging
from loads.data_loader import load_data
from output.clean_data import create_clean_output


def main():
    parser = argparse.ArgumentParser(description="Meridian trade data validator")
    parser.add_argument(
        "--validate",
        action="store_true",
        help="Validate and clean trade records"
    )

    args = parser.parse_args()

    if args.validate:
        logging.basicConfig(
            filename="validation.log",
            filemode="w",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        file_path = "data/meridian_trades_small.csv"
        trades = load_data(file_path)

        create_clean_output(trades)


if __name__ == "__main__":
    main()
