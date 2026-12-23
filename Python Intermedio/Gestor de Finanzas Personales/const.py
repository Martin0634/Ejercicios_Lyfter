from pathlib import Path

program_path = Path(__file__).parent.resolve()

HEADERS = ['Date', 'Description', 'Amount', 'Category', 'Type']
CSV_PATH = f'{program_path}/personal_finance_manager_data.csv'
CATEGORIES_CSV_PATH = f'{program_path}/personal_finance_manager_categories.csv'