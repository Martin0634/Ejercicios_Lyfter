from class_utilities import TransactionCategories, Transaction
from datetime import date, datetime

def validate_input_text_field(value):
    if not isinstance(value,(str)):
        return False
    if len(value.strip()) < 3:
        return 'Enter at least 3 characters.'
    elif len(value.strip()) > 50:
        return 'Enter up to 50 characters.'
    else:
        return True

def validate_input_amount(amount):
    result = ''
    if '.' in amount:
        if len(amount.split('.')[1]) > 2:
            result = 'No more than two decimals.'
            return result
    try:
        amount = float(amount)
    except ValueError:
        result = 'Enter a valid amount.'
        return result
    if not isinstance(amount,(float)):
        result = 'Enter a valid amount.'
        return result
    elif float(amount) < 0:
        result = 'Amount must be greater than 0.'
        return result
    else:
        return True

def validate_date(user_date):
    result = ''
    try:
        valid_date = date.fromisoformat(user_date)
    except ValueError:
        result = 'Enter a valid format date (yyyy-mm-dd).'
        return result
    today_date = date.today()
    if valid_date > today_date:
        result = 'Date can not be in the future.'
        return result
    return True

def validate_file_name(file_name):
    if len(file_name) < 1:
        return False
    for char in file_name:
        if not char.isalnum() and char != ' ':
            return False
    return True

def save_new_category(transaction_type, category_name, category_color):
    for category in TransactionCategories.all_categories:
        if category.transaction_type.strip().lower() == transaction_type.strip().lower() and category.name.strip().lower() == category_name.strip().lower():
            return False
    new_category = TransactionCategories(transaction_type.strip().lower(), category_name.strip().lower(), category_color.strip())
    new_category.add_new_category()
    return True

def sort_categories_by_type(transaction_type):
    category_by_type = []
    for item in TransactionCategories.all_categories:
        if item.transaction_type.strip().lower() == transaction_type.strip().lower():
            category_by_type.append(item)
    return category_by_type

def get_today_date():
    return datetime.now().strftime("%Y-%m-%d")

def add_transaction_to_transactions_data(transaction):
    new_category = TransactionCategories(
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