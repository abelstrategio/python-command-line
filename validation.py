import pandas as pd
from loderCSV import readCSV, referenceLoad
from report import write_report

trade_file = r"C:\Users\abelb\Week1- Strategio\meridian_trades_small.csv"
reference_file = r"C:\Users\abelb\Week1- Strategio\meridian_reference_data.csv"

trades = pd.DataFrame(readCSV(trade_file))             # yields trade rows
instruments = referenceLoad(reference_file)  # returns a list

#valid trade IDs
valid_id = trades["trade_id"].astype("string").str.fullmatch(
    r"TRD-[0-9A-F]{10}",
    na=False
)

#Keeps a record of all the rows
trades.insert(0, "record_id", range(1, len(trades) + 1))

#Identifies which trade id was duplicated
reused_id = trades["trade_id"].duplicated(keep=False)

#Sorts the collisions by trade_id
collisions = trades.loc[reused_id].sort_values("trade_id")

#Check if the entire row is duplicated, if so it will be flagged as a duplicate
duplicate_rows = trades.duplicated(keep=False)







#Checks for all the instrument_id columns that are missing or empty even whitespace
id_missing = trades["instrument_id"].fillna("").str.strip().eq("")

#same for instrument_type
type_present = trades["instrument_type"].fillna("").str.strip().ne("")

#copy the rows that have missing instrument_id but have instrument_type
unresolved = trades.loc[
    id_missing & type_present,
    ["trade_id", "instrument_id", "instrument_type"]
].copy()

unresolved.insert(0, "csv_row", unresolved.index + 2)




#if the date isn't in ISO format it will be flagged as invalid
date_invalid = trades["trade_date"].str.fullmatch(r"\d{4}-\d{2}-\d{2}", na=False) == False

#copy the invalid dates into a new dataframe
invalid_dates = trades.loc[date_invalid, ["trade_id", "trade_date"]].copy()





#converting the price column to float64
prices = pd.to_numeric(trades["price"], errors="coerce").astype("float64")

#flagging the prices that are missing or outside the range of 0 to 499.99
invalid_price = prices.isna() | prices.lt(0.00) | prices.gt(499.99)
                                      
invalid_prices = trades.loc[invalid_price, ["trade_id", "price"]].copy()




#creating the list of unique buyers
unique_buyers = trades["buyer"].str.strip().replace("", pd.NA).dropna().unique()

#if either counterparty is missing, it will be flagged as missing
missing_buyer = trades["buyer"].str.strip().eq("")
missing_seller = trades["seller"].str.strip().eq("")

#if the buyer and seller are the same, it will be flagged as equal
equal_counterparty = trades["buyer"].str.strip().eq(trades["seller"].str.strip())
equal_counterparty_trades = trades.loc[equal_counterparty, ["trade_id", "buyer", "seller"]].copy()

#if the buyer and seller are the same, it will be flagged as equal
if not equal_counterparty_trades.empty:
    print("Trades with equal buyer and seller:")
    print(equal_counterparty_trades)

missing_counterparties = trades.loc[missing_buyer | missing_seller, ["trade_id", "buyer", "seller"]].copy()

#copying each missing buyer and seller into their own dataframes
missing_buyer_trades = trades.loc[missing_buyer, ["trade_id", "buyer"]].copy()
missing_seller_trades = trades.loc[missing_seller, ["trade_id", "seller"]].copy()





duplicate_records = trades.loc[duplicate_rows].drop(columns=["record_id"])

#creating a dictionary of all the issues found in the trades
issue_groups = {
    "duplicate_rows": duplicate_records,
    "missing_instrument_ids": unresolved,
    "invalid_dates": invalid_dates,
    "invalid_prices": invalid_prices,
    "missing_counterparties": missing_counterparties,
    "same_buyer_and_seller": equal_counterparty_trades,
    "missing_buyer": missing_buyer_trades,
    "missing_seller": missing_seller_trades,
}

write_report(issue_groups, "validation_report.json")


