import finance_csv
import data_entry

def main():
    finance_csv.CSV.initialize_csv()
    create_entry()

def create_entry():
    date        = data_entry.get_date("Enter the date (DD-MM-YYYY) or press Enter to use the date today: ", allow_default=True)
    amount      = data_entry.get_amount()
    category    = data_entry.get_category()
    description = data_entry.get_description()

    finance_csv.CSV.create_entry(date, amount, category, description)

main();