import pytest
import actions
from class_utilities import Transaction, TransactionCategory
from datetime import date

#validate_input_text_field()
@pytest.mark.parametrize(
    "value, expected",
    [
        # Happy path
        ('abc', (True, '')),
        ('   abc   ', (True, '')),
        ('Salary', (True, '')),
        ('December wage', (True, '')),
        ('a' * 50, (True, '')),
        ('   ' + 'a' * 50 + '   ', (True, '')),
        
        # None string types
        (None, (False, 'Input must be text.')),
        (True, (False, 'Input must be text.')),
        (123, (False, 'Input must be text.')),
        (['string'], (False, 'Input must be text.')),
        (9.98, (False, 'Input must be text.')),
        
        # Too short
        ('ab', (False, 'Enter at least 3 characters.')),
        ('   ab   ', (False, 'Enter at least 3 characters.')),
        (' ', (False, 'Enter at least 3 characters.')),
        ('', (False, 'Enter at least 3 characters.')),
        
        # Too long
        ('a' * 51, (False, 'Enter up to 50 characters.')),
        ('   a   ' * 10, (False, 'Enter up to 50 characters.')),
        ('a' * 100, (False, 'Enter up to 50 characters.'))
    ]
)
def test_validate_input_text_field(value, expected):
    assert actions.validate_input_text_field(value) == expected


# validate_input_amount()
@pytest.mark.parametrize(
    "value, expected",
    [
        # Valid strings, ints, and floats
        ("1", (True, "")),
        ("0.01", (True, "")),
        ("25.5", (True, "")),
        ("25.50", (True, "")),
        ("  100.25  ", (True, "")),
        (42, (True, "")),
        (19.99, (True, "")),
        (100.0, (True, "")),
        
        # Invalid types
        (None, (False, "Enter a valid amount.")),
        (True, (False, "Enter a valid amount.")),
        (False, (False, "Enter a valid amount.")),
        ([], (False, "Enter a valid amount.")),
        ({}, (False, "Enter a valid amount.")),
        
        # Invalid strings
        ("", (False, "Enter a valid amount.")),
        ("   ", (False, "Enter a valid amount.")),
        ("abc", (False, "Enter a valid amount.")),
        ("$25.00", (False, "Enter a valid amount.")),
        ("25,50", (False, "Enter a valid amount.")),
        ("12.34.56", (False, "Enter a valid amount.")),
        
        # Scientific notation
        ("1e2", (False, "Enter a valid amount.")),
        ("1E5", (False, "Enter a valid amount.")),
        ("1e-5", (False, "Enter a valid amount.")),
        ("1e500", (False, "Enter a valid amount.")),
        
        # Non-finite values
        ("inf", (False, "Enter a valid amount.")),
        ("-inf", (False, "Enter a valid amount.")),
        ("INF", (False, "Enter a valid amount.")),
        (" inf ", (False, "Enter a valid amount.")),
        ("nan", (False, "Enter a valid amount.")),
        ("NaN", (False, "Enter a valid amount.")),
        (float("inf"), (False, "Enter a valid amount.")),
        (float("-inf"), (False, "Enter a valid amount.")),
        (float("nan"), (False, "Enter a valid amount.")),
        
        # Zero and negative amounts
        ("0", (False, "Amount must be greater than 0.")),
        (0, (False, "Amount must be greater than 0.")),
        (0.0, (False, "Amount must be greater than 0.")),
        ("0.00", (False, "Amount must be greater than 0.")),
        ("-1", (False, "Amount must be greater than 0.")),
        (-10, (False, "Amount must be greater than 0.")),
        ("-0.01", (False, "Amount must be greater than 0.")),
        ("-0.001", (False, "Amount must be greater than 0.")),
        
        # More than two decimal places
        ("0.001", (False, "No more than two decimals.")),
        ("10.123", (False, "No more than two decimals.")),
        ("25.000", (False, "No more than two decimals.")),
        (10.125, (False, "No more than two decimals.")),
    ]
)
def test_validate_input_amount(value, expected):
    assert actions.validate_input_amount(value) == expected

#validate_date()
@pytest.fixture
def frozen_date_today(monkeypatch):
    """Freeze data.today() to 2026-12-16 so future/past checks never drift."""
    class FakeDate(date):
        @classmethod
        def today(cls):
            return cls(2026, 12, 16)
    monkeypatch.setattr(actions, "date", FakeDate)

@pytest.mark.parametrize(
    "user_date, expected",
    [
        # Happy path
        ("2026-12-16", (True, "")),
        ("2026-12-15", (True, "")),
        ("  2026-12-01  ", (True, "")),
        ("2024-02-29", (True, "")),
        
        # Future dates
        ("2026-12-17", (False, "Date cannot be in the future.")),
        ("2027-01-01", (False, "Date cannot be in the future.")),
        
        # Wrong format or impossible calendar dates
        ("", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("   ", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("20261216", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("16-12-2026", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("12/16/2026", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("2026-02-30", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("2025-02-29", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("2026-13-01", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("2026-00-10", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("2026-12-32", (False, "Enter a valid date format (yyyy-mm-dd).")),
        ("not-a-date", (False, "Enter a valid date format (yyyy-mm-dd).")),
        
        # Non-string types
        (None, (False, "Enter a valid date format (yyyy-mm-dd).")),
        (20261216, (False, "Enter a valid date format (yyyy-mm-dd).")),
        (date(2026, 12, 16), (False, "Enter a valid date format (yyyy-mm-dd).")),
    ]
)
def test_validate_date(frozen_date_today, user_date, expected):
    assert actions.validate_date(user_date) == expected


#validate_file_name()
@pytest.mark.parametrize(
    "value, expected",
    [
        # Happy path
        ("report", (True, "")),
        ("my report 2026", (True, "")),
        ("December_2026-Finances", (True, "")),
        ("a", (True, "")),
        ("12345", (True, "")),
        ("gastos_café", (True, "")),
        ("my.report.2026", (True, "")),
        
        # Empty, whitespace-only, or non-string
        ("", (False, "Enter a file name.")),
        ("   ", (False, "Enter a file name.")),
        ("\t\n", (False, "Enter a file name.")),
        (None, (False, "Enter a file name.")),
        (123, (False, "Enter a file name.")),
        (["report"], (False, "Enter a file name.")),
        
        # Invalid .csv in file name
        ("report.csv", (False, "Don't include the file extension. Enter file name only.")),
        ("report.xls", (False, "Don't include the file extension. Enter file name only.")),
        
        # Disallowed characters
        ("my/file", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("my\\file", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("report:2026", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("budget*", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("finances?", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("my<file>", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("file|name", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ('file"name', (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("budget!", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
        ("report\nname", (False, "Use only letters, numbers, spaces, hyphens, underscores or dots.")),
    ]
)
def test_validate_file_name(value, expected):
    assert actions.validate_file_name(value) == expected

def test_validate_file_folder_happy_path():
    # Arrange
    file_folder = 'D:/'
    
    # Act
    result = actions.validate_file_folder(file_folder)
    
    # Assert
    assert result == (True, '')
    
    
def test_validate_file_folder_no_folder_selected():
    # Arrange
    file_folder = ''

    # Act
    result = actions.validate_file_folder(file_folder)

    # Assert
    assert result == (False, 'Select location folder.')
    
    
def test_add_transaction_to_transactions_data():
    # Arrange
    new_tx = ['2026-12-15', 'December wage', 5000.00, 'Salary', 'Income', '#2a9d8f']
    cat = TransactionCategory (
        new_tx[4],
        new_tx[3],
        new_tx[5]
    )
    
    tx = Transaction(
        new_tx[0],
        new_tx[1],
        new_tx[2],
        cat
    )
    
    # Act
    tx.add_valid_transaction()
    
    # Assert
    assert len(Transaction.all_transactions_data) == 1
    assert Transaction.all_transactions_data[0].date == '2026-12-15'
    assert Transaction.all_transactions_data[0].description == 'December wage'
    assert Transaction.all_transactions_data[0].amount == 5000.00
    assert Transaction.all_transactions_data[0].category == 'Salary'
    assert Transaction.all_transactions_data[0].type == 'Income'
    assert Transaction.all_transactions_data[0].background_color == '#2a9d8f'


def test_filter_transactions_by_date():
    # Arrange
    sample_transactions = [
        ['2026-12-05', 'December wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-11-05', 'November wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-12-09', 'December rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-11-09', 'November rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-12-02', 'December power', 87.89, 'Power', 'Expense', '#c1121f'],
        ['2026-11-03', 'November power', 77.46, 'Power', 'Expense', '#c1121f'],
        ['2026-12-16', 'December tips', 120.00, 'Tips', 'Income', '#2a9d8f'],
        ['2026-11-30', 'November water', 39.46, 'Water', 'Expense', '#c1121f']
    ]
    from_date = '2026-11-01'
    to_date = '2026-11-30'
    for transaction in sample_transactions:
        cat = TransactionCategory(
            transaction[4],
            transaction[3],
            transaction[5],
        )
        tx = Transaction(
            transaction[0],
            transaction[1],
            transaction[2],
            cat
        )
        tx.add_valid_transaction()
    
    # Act
    nov_tx = actions.filter_transactions_by_date(from_date, to_date)
    
    # Assert
    assert nov_tx[0].date == '2026-11-05'
    assert nov_tx[0].description == 'November wage'
    assert nov_tx[0].amount == 5000.00
    assert nov_tx[0].category == 'Salary'
    assert nov_tx[0].type == 'Income'
    assert nov_tx[0].background_color == '#2a9d8f'
    
    assert nov_tx[1].date == '2026-11-09'
    assert nov_tx[1].description == 'November rent'
    assert nov_tx[1].amount == 2300.00
    assert nov_tx[1].category == 'Rent'
    assert nov_tx[1].type == 'Expense'
    assert nov_tx[1].background_color == '#c1121f'
    
    assert nov_tx[2].date == '2026-11-03'
    assert nov_tx[2].description == 'November power'
    assert nov_tx[2].amount == 77.46
    assert nov_tx[2].category == 'Power'
    assert nov_tx[2].type == 'Expense'
    assert nov_tx[2].background_color == '#c1121f'
    
    assert nov_tx[3].date == '2026-11-30'
    assert nov_tx[3].description == 'November water'
    assert nov_tx[3].amount == 39.46
    assert nov_tx[3].category == 'Water'
    assert nov_tx[3].type == 'Expense'
    assert nov_tx[3].background_color == '#c1121f'
    
    
def test_filter_transactions_by_date_same_from_and_to_date():
    # Arrange
    sample_transactions = [
        ['2026-12-05', 'December wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-11-05', 'November wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-12-09', 'December rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-11-09', 'November rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-12-02', 'December power', 87.89, 'Power', 'Expense', '#c1121f'],
        ['2026-11-03', 'November power', 77.46, 'Power', 'Expense', '#c1121f'],
        ['2026-12-16', 'December tips', 120.00, 'Tips', 'Income', '#2a9d8f'],
        ['2026-11-30', 'November water', 39.46, 'Water', 'Expense', '#c1121f']
    ]
    from_date = '2026-11-05'
    to_date = '2026-11-05'
    for transaction in sample_transactions:
        cat = TransactionCategory(
            transaction[4],
            transaction[3],
            transaction[5],
        )
        tx = Transaction(
            transaction[0],
            transaction[1],
            transaction[2],
            cat
        )
        tx.add_valid_transaction()
    
    # Act
    nov_tx = actions.filter_transactions_by_date(from_date, to_date)
    
    # Assert
    assert nov_tx[0].date == '2026-11-05'
    assert nov_tx[0].description == 'November wage'
    assert nov_tx[0].amount == 5000.00
    assert nov_tx[0].category == 'Salary'
    assert nov_tx[0].type == 'Income'
    assert nov_tx[0].background_color == '#2a9d8f'
    

def test_filter_transactions_by_date_no_transactions():
    # Arrange
    sample_transactions = [
        ['2026-12-05', 'December wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-11-05', 'November wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-12-09', 'December rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-11-09', 'November rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-12-02', 'December power', 87.89, 'Power', 'Expense', '#c1121f'],
        ['2026-11-03', 'November power', 77.46, 'Power', 'Expense', '#c1121f'],
        ['2026-12-16', 'December tips', 120.00, 'Tips', 'Income', '#2a9d8f'],
        ['2026-11-30', 'November water', 39.46, 'Water', 'Expense', '#c1121f']
    ]
    from_date = '2026-10-01'
    to_date = '2026-10-31'
    for transaction in sample_transactions:
        cat = TransactionCategory(
            transaction[4],
            transaction[3],
            transaction[5],
        )
        tx = Transaction(
            transaction[0],
            transaction[1],
            transaction[2],
            cat
        )
        tx.add_valid_transaction()
    
    # Act
    no_tx = actions.filter_transactions_by_date(from_date, to_date)
    
    # Assert
    assert len(no_tx) == 0


def test_object_to_list():
    # Arrange
    cat = TransactionCategory(
        'Income',
        'Salary',
        '#2a9d8f'
    )
    tx = Transaction(
        '2026-12-05',
        'December wage',
        5000,
        cat
    )
    
    # Act
    result = actions.object_to_list([tx])
    
    # Assert
    assert result == [
        ['2026-12-05',
        'December wage',
        5000,
        'Salary',
        'Income',
        '#2a9d8f']
    ]


def test_get_row_color():
    # Arrange
    sample_transactions = [
        ['2026-12-05', 'December wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-11-05', 'November wage', 5000.00, 'Salary', 'Income', '#2a9d8f'],
        ['2026-12-09', 'December rent', 2300.00, 'Rent', 'Expense', '#c1121f'],
        ['2026-11-09', 'November rent', 2300.00, 'Rent', 'Expense', '#c1121f']
    ]
    
    # Act
    result = actions.get_row_color(sample_transactions)
    
    # Assert
    assert result == [
        (0, '#2a9d8f'),
        (1, '#2a9d8f'),
        (2, '#c1121f'),
        (3, '#c1121f')
    ]