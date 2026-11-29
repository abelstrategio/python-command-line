import argparse
import logging
from pathlib import Path

from validation import run_validation


def main():

    """
    Main function to parse command-line arguments and run merididian trade data validation.
    """
    parser = argparse.ArgumentParser(description="Validate Meridian trade data.")
    parser.add_argument("--validate", action="store_true", help="Validate the trade CSV")
    
    
    """
    Passes the trade and reference CSV files to the validation function.
    """
    parser.add_argument(
    "--trades",
    type=Path,
    default=Path(__file__).resolve().parent / "meridian_trades_small.csv",
    help="Trade CSV path",
    )

    parser.add_argument(
    "--reference",
    type=Path,
    default=Path(__file__).resolve().parent / "meridian_reference_data.csv",
    help="Reference CSV path",
    )

    parser.add_argument(
        "--report",
        type=Path,
        default=Path("validation_report.json"),
        help="Where to write the report",
    )

    """
    Will output a log file with all the errors that were found in the validation.
    """

    parser.add_argument(
        "--log",
        type=Path,
        default=Path("validation_errors.log"),
        help="Where to write errors",
    )
    args = parser.parse_args()

    """
    If no --validate flag is given, the program will exit with an error message.
    """

    #If the --validate flag is not provided, an error message will be given.
    if not args.validate:
        parser.error("include --validate")


        """
        Wrtites the log file with all the errors found.
        """
    logging.basicConfig(
        filename=args.log,
        filemode="w",
        level=logging.ERROR,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    run_validation(args.trades, args.reference, args.report)
    print(f"Report written to {args.report}")
    print(f"Error log written to {args.log}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())