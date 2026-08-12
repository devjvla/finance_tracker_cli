import pandas as pd;
import csv
from datetime import datetime

# Import local variables
import variables

class CSV:
    CSV_FILE = "finance_data.csv"
    COLUMNS = ["date", "amount", "category", "description"]

    @classmethod
    def initialize_csv(self):
        try:
            pd.read_csv(self.CSV_FILE)
        except FileNotFoundError:
            df = pd.DataFrame(columns=self.COLUMNS)
            df.to_csv(self.CSV_FILE, index=False)

    @classmethod
    def create_transaction(self, date, amount, category, description):
        new_entry = {
            "date": date,
            "amount": amount,
            "category": category,
            "description": description
        }

        with open(self.CSV_FILE, mode='a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=self.COLUMNS)
            writer.writerow(new_entry)

        print("Entry added successfully!")

    @classmethod
    def get_transactions(self, start_date, end_date):
        df = pd.read_csv(self.CSV_FILE)

        # Convert date column to datetime for filtering
        df["date"] = pd.to_datetime(df["date"], format=variables.DATE_FORMAT)

        # Inputs are string so we need to convert them to datetime too
        start_date = datetime.strptime(start_date, variables.DATE_FORMAT)
        end_date = datetime.strptime(end_date, variables.DATE_FORMAT)

        # Filter the DataFrame based on the date range
        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask].sort_values(by="date")

        if filtered_df.empty:
            print("No transactions found.")
        else:
            print(f"Transaction from {start_date.strftime(variables.DATE_FORMAT)} to {end_date.strftime(variables.DATE_FORMAT)}:")
            print(filtered_df.to_string(index=False, formatters={"date": lambda x: x.strftime(variables.DATE_FORMAT)}))

