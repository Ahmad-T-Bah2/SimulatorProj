# Meridian Trade Data Validator

## Overview

Meridian is a Python-based data validation and cleaning tool designed to identify data-quality issues in trade records.

The application checks trade records against defined validation rules, logs identified issues, and generates a cleaned CSV file containing records that pass the required checks.

## Features

- Validates trade IDs and instrument types.
- Checks for duplicate records and duplicate trade IDs.
- Identifies missing buyer and seller information.
- Detects self-trades.
- Validates trade dates and date ranges.
- Checks instrument IDs against reference data.
- Validates trade quantities and prices.
- Logs validation findings to a separate log file.
- Generates a cleaned CSV output.

## Technologies

- Python
- Pandas
- Logging
- Argparse
- Unittest

## Project Structure
Week1/
├── data/
│   ├── meridian_trades_small.csv
│   └── meridian_reference_data.csv
├── loads/
│   └── data_loader.py
├── validators/
│   └── validation.py
├── output/
│   └── clean_data.py
├── Tests/
│   └── test_validation.py
├── main.py
├── pyproject.toml
└── README.md

## Installation

Clone the repository:


git clone <repository-url>
cd SimulatorProj

Create and activate a virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install the project:


python -m pip install -e .

## Usage

Run the validation process:

meridian --validate

The application reads the trade records, performs validation checks, logs findings, and generates the cleaned output.

## Output

- output/clean_trades.csv — cleaned trade records.
- validation.log — recorded validation findings.

## Testing

Run the unit tests:

python -m unittest discover -s Tests

## Author

Ahmad Bah


PSA

The date formats was found in the data documentation in the data quality issues. It says there are 4 total readable date formats so I read all of those in and convert them to one consistent one if valid. 
