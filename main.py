import finance_csv
import data_entry

def main():
    finance_csv.CSV.initialize_csv()
    get_transactions()

def create_transaction():
    date        = data_entry.get_date("Enter the date (DD-MM-YYYY) or press Enter to use the date today: ", allow_default=True)
    amount      = data_entry.get_amount()
    category    = data_entry.get_category()
    description = data_entry.get_description()

    finance_csv.CSV.create_transaction(date, amount, category, description)

def get_transactions():
    start_date = data_entry.get_date("Enter the start date (DD-MM-YYYY): ")
    end_date   = data_entry.get_date("Enter the end date (DD-MM-YYYY) or press Enter to use the date today: ", allow_default=True)

    finance_csv.CSV.get_transactions(start_date, end_date)

main();