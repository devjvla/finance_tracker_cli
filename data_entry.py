from datetime import datetime

DATE_FORMAT = "%m-%d-%Y";
CATEGORIES = { "F": "Food", "T": "Transport", "E": "Entertainment", "H": "Health", "O": "Other" }

def get_date(prompt, allow_default=False):
    date_str = input(prompt)

    # If the user doesn't provide date, return today's date.
    if allow_default and not date_str:
        return datetime.today().strftime(DATE_FORMAT)

    try:
        valid_date = datetime.strptime(date_str, DATE_FORMAT)

        return valid_date.strftime(DATE_FORMAT)
    except ValueError:
        print("Invalid date format. Please enter MM-DD-YYYY.")

        return get_date(prompt, allow_default)
    
def get_amount():
    try:
        amount = float(input("Enter the amount: "))

        if amount <= 0:
            raise ValueError("Amount must be a positive non-zero value.")

        return amount
    except ValueError as e:
        print(e)
        return get_amount()

def get_category():
    category = input("Enter the category: (F)ood, (T)ransport, (E)ntertainment, (H)ealth, (O)ther: ").upper()

    if category in CATEGORIES:
        return CATEGORIES[category]

    print("Invalid category. Please choose from the provided options.")

    return get_category()

def get_description():
    return input("Enter a description for the entry: ")