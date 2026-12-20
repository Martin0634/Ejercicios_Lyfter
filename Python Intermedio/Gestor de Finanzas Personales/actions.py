from class_utilities import TransactionCategory, Transaction
from datetime import date, datetime
import math

def validate_input_text_field(value):
    if not isinstance(value,(str)):
        return False, 'Input must be text.'
    cleaned_input = value.strip()
    if len(cleaned_input) < 3:
        return False, 'Enter at least 3 characters.'
    elif len(cleaned_input) > 50:
        return False, 'Enter up to 50 characters.'
    else:
        return True, ''


def validate_input_amount(amount):
    if not isinstance(amount,(str, int, float)) or isinstance(amount,bool):
            return False, 'Enter a valid amount.'
    cleaned_input = str(amount).strip()
    if "e" in cleaned_input.lower():
        return False, 'Enter a valid amount.'
    try:
        parsed_input = float(amount)
    except ValueError:
        return False, 'Enter a valid amount.'
    if not math.isfinite(parsed_input):
        return False, 'Enter a valid amount.'
    if parsed_input <= 0:
        return False, 'Amount must be greater than 0.'
    if '.' in cleaned_input and len(cleaned_input.split('.')[1]) > 2:
        return False, 'No more than two decimals.'
    return True, ''

def validate_date(user_date):
    if not isinstance(user_date, str):
        return False, 'Enter a valid date format (yyyy-mm-dd).'
    try:
        valid_date = date.fromisoformat(user_date.strip())
    except ValueError:
        return False, 'Enter a valid date format (yyyy-mm-dd).'
    if valid_date.isoformat() != user_date.strip():
        return False, 'Enter a valid date format (yyyy-mm-dd).'
    if valid_date > date.today():
        return False, 'Date cannot be in the future.'
    return True, ''

def validate_file_name(file_name):
    if not isinstance(file_name, str) or not file_name.strip():
        return False, 'Enter a file name.'
    if '.csv' in file_name or '.xls' in file_name:
        return False, "Don't include the file extension. Enter file name only."
    if not all(char.isalnum() or char in (" ", "_", "-", ".") for char in file_name):
        return False, 'Use only letters, numbers, spaces, hyphens, underscores or dots.'
    return True, ''

def validate_file_folder(path):
    if not path:
        return False, 'Select location folder.'
    else:
        return True, ''

def validate_category(category):
    if category == 'Select a category':
        return False, 'Select a category.'
    else:
        return True, ''

def save_new_category(transaction_type, category_name, category_color):
    for category in TransactionCategory.all_categories:
        if category.transaction_type.strip().lower() == transaction_type.strip().lower() and category.name.strip().lower() == category_name.strip().lower():
            return False
    new_category = TransactionCategory(transaction_type.strip().lower(), category_name.strip().lower(), category_color.strip())
    new_category.add_new_category()
    return True

def get_today_date():
    return datetime.now().strftime("%Y-%m-%d")

def add_transaction_to_transactions_data(transaction):
    new_category = TransactionCategory(
        transaction[4].capitalize(),
        transaction[3].capitalize(),
        transaction[5].strip()
    )
    new_transaction = Transaction(
        transaction[0],
        transaction[1],
        transaction[2].capitalize(),
        new_category
    )
    new_transaction.add_valid_transaction()

def filter_transactions_by_date(from_date, to_date):
    if validate_date(from_date) and validate_date(to_date):
        filtered_transactions = []
        for transaction in Transaction.all_transactions_data:
            if from_date <= transaction.date <= to_date:
                filtered_transactions.append(transaction)
    return filtered_transactions

def object_to_list(transactions):
    data_list = []
    for transaction in transactions:
        new_transaction = [
            transaction.date,
            transaction.description,
            transaction.amount,
            transaction.category,
            transaction.type,
            transaction.background_color
        ]
        data_list.append(new_transaction)
    return data_list

def get_row_color(transactions_list):
    row_colors = []
    for index, row in enumerate(transactions_list):
        row_colors.append((index, row[5].strip()))
    return row_colors