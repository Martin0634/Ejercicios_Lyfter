import data
from unittest.mock import MagicMock
import csv

#get_transactions_data()
def test_get_transactions_data_happy_path(tmp_path, monkeypatch):
    # Arrange
    fake_csv = tmp_path / "transactions.csv"
    fake_csv.write_text(
        "date,description,amount,category,type,background color\n"
        "2026-12-10,December wage,2500.00,Salary,Income,#2a9d8f\n"
        "2026-12-11,Groceries,85.50,Groceries,Expense,#c1121f\n",
        encoding="utf-8",
        )
    
    mock_category_cls = MagicMock()
    mock_transaction_cls = MagicMock()

    monkeypatch.setattr(data, "CSV_PATH", fake_csv)
    monkeypatch.setattr(data, "TransactionCategory", mock_category_cls)
    monkeypatch.setattr(data, "Transaction", mock_transaction_cls)
    
    # Act
    result = data.get_transactions_data()
        
    # Assert
    assert result is True
    assert mock_category_cls.call_count == 2
    assert mock_transaction_cls.call_count == 2
    
    #for TransactionCategory object
    mock_category_cls.assert_any_call("Income", "Salary", "#2a9d8f")
    mock_category_cls.return_value.add_new_category.assert_called()
    
    #for Transaction object
    mock_transaction_cls.assert_any_call(
        "2026-12-10", "December wage", "2500.00", mock_category_cls.return_value
    )
    mock_transaction_cls.return_value.add_valid_transaction.assert_called()

def test_get_transactions_data_file_not_found(tmp_path, monkeypatch):
    # Arrange
    missing_csv = tmp_path / "does_not_exist.csv"
    monkeypatch.setattr(data, "CSV_PATH", missing_csv)

    # Act
    result = data.get_transactions_data()

    # Assert
    assert result is False

def test_get_transactions_data_empty_csv(tmp_path, monkeypatch):
    # Arrange
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("", encoding="utf-8")

    mock_category_cls = MagicMock()
    mock_transaction_cls = MagicMock()

    # Act
    monkeypatch.setattr(data, "CSV_PATH", empty_csv)
    monkeypatch.setattr(data, "TransactionCategory", mock_category_cls)
    monkeypatch.setattr(data, "Transaction", mock_transaction_cls)

    result = data.get_transactions_data()

    # Assert
    assert result is True
    mock_category_cls.assert_not_called()
    mock_transaction_cls.assert_not_called()

def test_get_categories_data_happy_path(tmp_path, monkeypatch):
    # Arrange
    fake_csv = tmp_path / "transactions.csv"
    fake_csv.write_text(
        "Type,Category,BG color\n"
        "Income,Salary,#2a9d8f\n"
        "Expense,Rent,#c1121f\n",
        encoding="utf-8",
        )
    
    mock_category_cls = MagicMock()

    monkeypatch.setattr(data, "CATEGORIES_CSV_PATH", fake_csv)
    monkeypatch.setattr(data, "TransactionCategory", mock_category_cls)
    
    # Act
    result = data.get_categories_data()
        
    # Assert
    assert result is True
    assert mock_category_cls.call_count == 2
    
    #for TransactionCategory object
    mock_category_cls.assert_any_call("Income", "Salary", "#2a9d8f")
    mock_category_cls.return_value.add_new_category.assert_called()
    

def test_get_categories_data_file_not_found(tmp_path, monkeypatch):
    # Arrange
    missing_csv = tmp_path / "does_not_exist.csv"
    monkeypatch.setattr(data, "CATEGORIES_CSV_PATH", missing_csv)

    # Act
    result = data.get_categories_data()

    # Assert
    assert result is False

def test_get_categories_data_empty_csv(tmp_path, monkeypatch):
    # Arrange
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("", encoding="utf-8")

    mock_category_cls = MagicMock()
    mock_transaction_cls = MagicMock()

    # Act
    monkeypatch.setattr(data, "CATEGORIES_CSV_PATH", empty_csv)
    monkeypatch.setattr(data, "TransactionCategory", mock_category_cls)

    result = data.get_categories_data()

    # Assert
    assert result is True
    mock_category_cls.assert_not_called()


#save_data_to_csv()
def test_save_data_to_csv_happy_path(tmp_path, monkeypatch):
    # Arrange
    fake_csv = tmp_path / "transactions.csv"
    sample_rows = [
        {
            "date": "2026-12-10",
            "description": "December wage",
            "amount": "2500.00",
            "type": "Income",
            "category": "Salary",
            "color": "#2a9d8f",
        },
        {
            "date": "2026-12-11",
            "description": "Hannaford",
            "amount": "85.50",
            "type": "Expense",
            "category": "Groceries",
            "color": "#c1121f",
        },
    ]

    monkeypatch.setattr(data, "CSV_PATH", fake_csv)
    monkeypatch.setattr(data.Transaction, "all_transactions_data", [object()])
    monkeypatch.setattr(data.Transaction, "switching_data_output", lambda data_type='dict': sample_rows)

    # Act
    result = data.save_data_to_csv()

    # Assert
    assert result == (True, 'Data saved to file.')
    assert fake_csv.exists()

    with open(fake_csv, "r", encoding="utf-8", newline="") as file:
        saved_rows = list(csv.DictReader(file))

    assert saved_rows == sample_rows

def test_save_data_to_csv_missing_directory(tmp_path, monkeypatch):
    # Arrange
    bad_path = tmp_path / "non_existent_folder" / "transactions.csv"
    monkeypatch.setattr(data, "CSV_PATH", bad_path)
    monkeypatch.setattr(data.Transaction, "all_transactions_data", [object()])

    # Act
    result = data.save_data_to_csv()

    # Assert
    assert result == (False, 'Error saving file. Destination folder not found.')

def test_save_data_to_csv_no_data(tmp_path, monkeypatch):
    # Arrange
    fake_csv = tmp_path / "transactions.csv"
    monkeypatch.setattr(data, "CSV_PATH", fake_csv)
    monkeypatch.setattr(data.Transaction, "all_transactions_data", [])

    # Act
    result = data.save_data_to_csv()

    # Assert
    assert result == (False, 'No transactions to save.')
    assert not fake_csv.exists()

def test_save_data_to_csv_permission_error(tmp_path, monkeypatch):
    # Arrange
    sample_rows = [
        {
            "date": "2026-12-10",
            "description": "December wage",
            "amount": "2500.00",
            "type": "Income",
            "category": "Salary",
            "color": "#2a9d8f",
        },
        {
            "date": "2026-12-11",
            "description": "Hannaford",
            "amount": "85.50",
            "type": "Expense",
            "category": "Groceries",
            "color": "#c1121f",
        },
    ]
    
    monkeypatch.setattr(data.Transaction, "all_transactions_data", [object()])
    monkeypatch.setattr(data.Transaction, "switching_data_output", lambda data_type='dict': sample_rows)
    
    def raise_permission_error(*args, **kwargs):
        raise PermissionError("File is open in another program")

    monkeypatch.setattr("builtins.open", raise_permission_error)

    # Act
    result = data.save_data_to_csv()

    # Assert
    assert result == (False, 'Error saving file. Access denied.')


#export_data_to_new_file()
def test_export_data_no_data(tmp_path, monkeypatch):
    # Arrange
    export_file = tmp_path / "export.csv"
    monkeypatch.setattr(data.Transaction, "all_transactions_data", [])

    # Act
    result = data.export_data_to_new_file(export_file)

    # Assert
    assert result == (False, "No data to export.")
    assert not export_file.exists()


def test_export_data_to_new_file_happy_path(tmp_path, monkeypatch):
    # Arrange
    export_file = tmp_path / "export.csv"
    sample_dict = [
        {"Date": "2026-12-10", "Description": "December wage", "Amount": "2500.00"},
        {"Date": "2026-12-11", "Description": "Hannaford", "Amount": "85.50"},
    ]
    sample_list = [
        ["2026-12-10", "December wage", "2500.00"],
        ["2026-12-11", "Hannaford", "85.50"],
    ]
    
    def fake_switching_data_output(data_type, export=None):
        if data_type == "dict":
            return sample_dict
        if data_type == "list":
            return sample_list

    monkeypatch.setattr(data.Transaction, "all_transactions_data", [object()])
    monkeypatch.setattr(data.Transaction, "switching_data_output", fake_switching_data_output)
    monkeypatch.setattr(data.Transaction, "get_total_income", lambda: 2500.00)
    monkeypatch.setattr(data.Transaction, "get_total_expense", lambda: 85.50)
    monkeypatch.setattr(data.Transaction, "get_balance", lambda: 2414.50)

    # Act
    result = data.export_data_to_new_file(export_file)

    # Assert
    assert result == (True, f'File saved. {export_file}')
    assert export_file.exists()

    with open(export_file, "r", encoding="utf-8", newline="") as file:
        rows = list(csv.reader(file))

    assert rows == [
        ["Date", "Description", "Amount"],
        ["2026-12-10", "December wage", "2500.00"],
        ["2026-12-11", "Hannaford", "85.50"],
        [],
        [],
        ["Totals"],
        ["Total Income: $2500.0"],
        ["Total Expense: $85.5"],
        ["Balance: $2414.5"],
    ]


def test_export_data_permission_error(tmp_path, monkeypatch):
    # Arrange
    export_file = tmp_path / "locked_export.csv"
    monkeypatch.setattr(data.Transaction, "all_transactions_data", [object()])

    def raise_permission_error(*args, **kwargs):
        raise PermissionError("File is open in another program")

    monkeypatch.setattr("builtins.open", raise_permission_error)

    # Act
    result = data.export_data_to_new_file(export_file)

    #Assert
    assert result == (False, 'Error saving file. Access denied.')

# save_category_to_csv()
def test_save_category_to_csv_happy_path(tmp_path, monkeypatch):
    # Arrange
    fake_csv = tmp_path / "categories.csv"
    sample_rows = [
        {"Type": "Income", "Name": "Salary", "BG Color": "#2a9d8f"},
        {"Type": "Expense", "Name": "Rent", "BG Color": "#c1121f"},
    ]

    monkeypatch.setattr(data, "CATEGORIES_CSV_PATH", fake_csv)
    monkeypatch.setattr(data.TransactionCategory, "all_categories", [object()])
    monkeypatch.setattr(data.TransactionCategory, "categories_to_dict", lambda: sample_rows)

    # Act
    result = data.save_category_to_csv()

    # Assert
    assert result == (True, 'Category saved to file.')
    assert fake_csv.exists()

    with open(fake_csv, "r", encoding="utf-8", newline="") as file:
        saved_rows = list(csv.DictReader(file))

    assert saved_rows == sample_rows


def test_save_category_to_csv_no_data(tmp_path, monkeypatch):
    # Arrange
    fake_csv = tmp_path / "categories.csv"
    monkeypatch.setattr(data, "CATEGORIES_CSV_PATH", fake_csv)
    monkeypatch.setattr(data.TransactionCategory, "all_categories", [])

    # Act
    result = data.save_category_to_csv()

    # Assert
    assert result == (False, 'No categories to save.')
    assert not fake_csv.exists()


def test_save_category_to_csv_missing_directory(tmp_path, monkeypatch):
    # Arrange
    bad_path = tmp_path / "non_existent_folder" / "categories.csv"
    monkeypatch.setattr(data, "CATEGORIES_CSV_PATH", bad_path)
    monkeypatch.setattr(data.TransactionCategory, "all_categories", [object()])

    # Act
    result = data.save_category_to_csv()

    # Assert
    assert result == (False, 'Error saving file. Destination folder not found.')

def test_save_category_to_csv_permission_error(tmp_path, monkeypatch):
    # Arrange
    monkeypatch.setattr(data.TransactionCategory, "all_categories", [object()])
    
    def raise_permission_error(*args, **kwargs):
        raise PermissionError("File is open in another program")

    monkeypatch.setattr("builtins.open", raise_permission_error)

    # Act
    result = data.save_category_to_csv()

    # Assert
    assert result == (False, 'Error saving file. Access denied.')