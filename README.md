# Meridian Trade Validator

A Python command-line tool that checks Meridian trade CSV data and produces an issues report and a cleaned CSV.

## Requirements

- Python
- pandas (installed with the project)

## Install

In PowerShell, go to the project folder and install the command:

`cd "C:\Users\abelb\Week1- Strategio"`

`python -m pip install -e .`


If PowerShell recognizes the meridian command, run:

`meridian --validate`

Alternatively, run the CLI directly from the project folder:

`python .\meridian_cli.py --validate`

By default, the tool expects `meridian_trades_small.csv` and `meridian_reference_data.csv` beside `meridian_cli.py`. To use different files, specify paths:

`meridian --validate --trades "C:\path\trades.csv" --reference "C:\path\reference.csv"`

The report and log paths can also be specified with `--report` and `--log`.

## Output files

`validation_report.json` — issues grouped by type.
`validation_errors.log` — configured error log.
`meridian_trades_cleaned.csv` — rows that pass the checks, saved beside the trade CSV.
The cleaned file excludes invalid rows and extra copies of exact duplicate rows. It does not guess how to correct invalid data.


The cleaned file excludes invalid rows and extra copies of exact duplicate rows. It does not guess how to correct invalid data.

## Run Tests

Run the unit tests
From the project folder:

`python -m unittest discover -v`
