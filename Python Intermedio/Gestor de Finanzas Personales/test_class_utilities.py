import pytest
from class_utilities import Transaction, TransactionCategory


@pytest.fixture(autouse=True)
def reset_class_state():
    """Clear shared class lists before and after every test."""
    TransactionCategory.all_categories.clear()
    Transaction.all_transactions_data.clear()
    yield
    TransactionCategory.all_categories.clear()
    Transaction.all_transactions_data.clear()


# TransactionCategory Tests
def test_add_new_category_and_get_all():
    # Arrange
    cat1 = TransactionCategory("Income", "Salary", "#2a9d8f")
    cat2 = TransactionCategory("Expense", "Groceries", "#c1121f")

    # Act
    cat1.add_new_category()
    cat2.add_new_category()

    # Assert
    assert len(TransactionCategory.all_categories) == 2
    assert TransactionCategory.get_all_categories() == ["Salary", "Groceries"]


def test_add_new_category_ignores_duplicates_case_and_spaces():
    # Arrange
    cat1 = TransactionCategory("Expense", "Groceries", "#c1121f")
    cat_duplicate = TransactionCategory("  expense ", "  GROCERIES  ", "#000000")

    # Act
    cat1.add_new_category()
    cat_duplicate.add_new_category()

    # Assert
    assert len(TransactionCategory.all_categories) == 1
    assert TransactionCategory.get_all_categories() == ["Groceries"]


def test_add_new_category_allows_same_name_under_different_type():
    # Arrange
    income_other = TransactionCategory("Income", "Other", "#2a9d8f")
    expense_other = TransactionCategory("Expense", "Other", "#c1121f")

    # Act
    income_other.add_new_category()
    expense_other.add_new_category()

    # Assert
    assert len(TransactionCategory.all_categories) == 2
    assert TransactionCategory.get_all_categories() == ["Other", "Other"]


def test_sort_categories_by_type():
    # Arrange
    cat1 = TransactionCategory("Income", "Salary", "#2a9d8f")
    cat2 = TransactionCategory("Expense", "Groceries", "#c1121f")
    cat1.add_new_category()
    cat2.add_new_category()
    
    # Act
    income_categories = TransactionCategory.sort_categories_by_type('income')
    expense_categories = TransactionCategory.sort_categories_by_type('Expense')
    
    # Assert
    assert len(income_categories) == 1
    assert len(expense_categories) == 1
    assert income_categories[0].transaction_type == 'Income'
    assert expense_categories[0].transaction_type == 'Expense'


# Transaction Tests
def test_add_valid_transaction():
    # Arrange
    salary_cat = TransactionCategory("Income", "Salary", "#2a9d8f")
    tx = Transaction("2026-12-10", "December wage", "2500.00", salary_cat)

    # Act
    tx.add_valid_transaction()

    # Assert
    assert len(Transaction.all_transactions_data) == 1
    assert Transaction.all_transactions_data[0] is tx
    assert tx.category == "Salary"
    assert tx.type == "Income"
    assert tx.background_color == "#2a9d8f"


# switching_data_output()
def test_switching_data_output_dict():
    # Arrange
    cat = TransactionCategory('expense', 'groceries', '  #c1121f  ')
    tx = Transaction('2026-12-11', 'hannaford', "12.345", cat)
    tx.add_valid_transaction()

    # Act and Assert
    # Default (export=None): includes formatted fields and Background Color
    assert Transaction.switching_data_output(data_type='dict') == [
        {
            "Date": "2026-12-11",
            "Description": "Hannaford",
            "Amount": 12.35,
            "Category": "Groceries",
            "Type": "Expense",
            "Background Color": "#c1121f",
        }
    ]

    # Export mode (export=True): omits Background Color
    assert Transaction.switching_data_output(data_type='dict', export=True) == [
        {
            "Date": "2026-12-11",
            "Description": "Hannaford",
            "Amount": 12.35,
            "Category": "Groceries",
            "Type": "Expense",
        }
    ]
    
def test_switching_data_output_list():
    # Arrange
    cat = TransactionCategory('expense', 'groceries', '#c1121f')
    tx = Transaction('2026-12-15', 'hannaford', '12.345', cat)
    tx.add_valid_transaction()
    
    # Act and Assert
    # Default (export=None): includes formatted fields and Background Color
    assert Transaction.switching_data_output(data_type='list') == [
        ['2026-12-15',
        'Hannaford',
        12.35,
        'Groceries',
        'Expense',
        '#c1121f']
    ]
    
    # Export mode (export=True): omits Background Color
    assert Transaction.switching_data_output(data_type='list', export=True) == [
        ['2026-12-15',
        'Hannaford',
        12.35,
        'Groceries',
        'Expense',]
    ]

def test_switching_data_output_invalid_parameter():
    # Arrange
    cat = TransactionCategory('expense', 'groceries', '#c1121f')
    tx = Transaction('2026-12-15', 'hannaford', '12.345', cat)
    tx.add_valid_transaction()
    
    # Act and Assert
    # Invalid Parameter
    with pytest.raises(ValueError) as err:
        Transaction.switching_data_output(data_type='lists')
    
    assert str(err.value) == 'Internal error. Invalid parameter.'

# Totals and balance
def test_totals_and_balance():
    # Arrange
    income_cat = TransactionCategory("  INCOME ", "Salary", "#2a9d8f")
    expense_cat = TransactionCategory("Expense", "Rent", "#c1121f")

    # Act
    Transaction("2026-12-01", "Paycheck 1", "1500.25", income_cat).add_valid_transaction()
    Transaction("2026-12-15", "Paycheck 2", "1500.50", income_cat).add_valid_transaction()
    Transaction("2026-12-05", "Apartment", "1200.10", expense_cat).add_valid_transaction()
    Transaction("2026-12-10", "Electric", "85.40", expense_cat).add_valid_transaction()

    # Assert
    assert Transaction.get_total_income() == 3000.75
    assert Transaction.get_total_expense() == 1285.50
    assert Transaction.get_balance() == 1715.25


def test_totals_and_balance_when_empty():
    # Assert
    assert Transaction.get_total_income() == 0
    assert Transaction.get_total_expense() == 0
    assert Transaction.get_balance() == 0