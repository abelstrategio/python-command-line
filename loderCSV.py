import csv
import json

columnsExpected = ['trade_id', 'instrument_id', 'instrument_type', 'trade_date', 
                   'buyer', 'seller', 'quantity', 'price', 'trade_status']

reference_columns = [
    "instrument_id", "instrument_name", "asset_class", "instrument_type",
    "trading_venue", "issuer", "currency", "status"
]

def load_csv(file_path):
    try:
        return open(file_path, 'r')
    except FileNotFoundError:
        raise FileNotFoundError("File not found")

def readCSV(file_path):
    with load_csv(file_path) as csvfile:
        reader = csv.DictReader(csvfile)

        if reader.fieldnames != columnsExpected:
            raise ValueError(f"CSV file does not have the expected columns. Expected: {columnsExpected}, Found: {reader.fieldnames}")
        for row in reader:
            yield row

def referenceLoad(file_path):
        with load_csv(file_path) as csvfile:
            reader = csv.DictReader(csvfile)

            if reader.fieldnames != reference_columns:
                raise ValueError(f"Reference CSV file does not have the expected columns. Expected: {reference_columns}, Found: {reader.fieldnames}")
            
            return list(reader)
