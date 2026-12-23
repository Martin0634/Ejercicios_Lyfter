import csv
from const import CSV_PATH, CATEGORIES_CSV_PATH
from class_utilities import Transaction, TransactionCategory

def get_transactions_data():
    try:
        with open(CSV_PATH, 'r', encoding='utf-8') as file:
            personal_finance_manager_data = csv.DictReader(file)
            for transaction in personal_finance_manager_data:
                new_category = TransactionCategory(
                    transaction[personal_finance_manager_data.fieldnames[4]],
                    transaction[personal_finance_manager_data.fieldnames[3]],
                    transaction[personal_finance_manager_data.fieldnames[5]]
                    )
                new_category.add_new_category()
                new_transaction = Transaction(
                    transaction[personal_finance_manager_data.fieldnames[0]],
                    transaction[personal_finance_manager_data.fieldnames[1]],
                    transaction[personal_finance_manager_data.fieldnames[2]],
                    new_category
                    )
                new_transaction.add_valid_transaction()
        return True
    except FileNotFoundError as err:
        return False

def get_categories_data():
    try:
        with open(CATEGORIES_CSV_PATH, 'r', encoding='utf-8') as file:
            categories_data = csv.DictReader(file)
            for category in categories_data:
                new_category = TransactionCategory(
                    category[categories_data.fieldnames[0]],
                    category[categories_data.fieldnames[1]],
                    category[categories_data.fieldnames[2]]
                    )
                new_category.add_new_category()
        return True
    except FileNotFoundError as err:
        return False

def save_data_to_csv():
    if not Transaction.all_transactions_data:
        return False, 'No transactions to save.'
    try:
        with open(CSV_PATH, 'w', encoding='utf-8', newline='') as file:
            data_to_dict = Transaction.switching_data_output('dict')
            headers = list(data_to_dict[0].keys())
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data_to_dict)
            return True, 'Data saved to file.'
    except FileNotFoundError as err:
        return False, 'Error saving file. Destination folder not found.'
    except PermissionError as err:
        return False, 'Error saving file. Access denied.'

def save_category_to_csv():
    if not TransactionCategory.all_categories:
        return False, 'No categories to save.'
    try:
        with open(CATEGORIES_CSV_PATH, 'w', encoding='utf-8', newline='') as file:
            categories_to_dict = TransactionCategory.categories_to_dict()
            headers = list(categories_to_dict[0].keys())
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(categories_to_dict)
            return True, 'Category saved to file.'
    except FileNotFoundError as err:
        return False, 'Error saving file. Destination folder not found.'
    except PermissionError as err:
        return False, 'Error saving file. Access denied.'

def export_data_to_new_file(user_path):
    if not Transaction.all_transactions_data:
        return False, 'No data to export.'
    try:
        with open(user_path, 'w', encoding='utf-8', newline='') as file:
            data_to_dict = Transaction.switching_data_output('dict', export=True)
            totals = ['Totals']
            total_income = ['Total Income: $' + str(Transaction.get_total_income())]
            total_expense = ['Total Expense: $' + str(Transaction.get_total_expense())]
            balance = ['Balance: $' + str(Transaction.get_balance())]
            headers = list(data_to_dict[0].keys())
            data_to_list = Transaction.switching_data_output('list', export=True)
            writer = csv.writer(file)
            writer.writerow(headers)
            writer.writerows(data_to_list)
            writer.writerow([])
            writer.writerow([])
            writer.writerow(totals)
            writer.writerow(total_income)
            writer.writerow(total_expense)
            writer.writerow(balance)
            return True, f'File saved. {user_path}'
    except FileNotFoundError as err:
        return False, 'Error saving file. Destination folder not found.'
    except PermissionError as err:
        return False, 'Error saving file. Access denied.'