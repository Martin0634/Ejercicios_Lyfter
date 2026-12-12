import pytest
from actions import validate_input_text_field, validate_input_amount, validate_date, validate_file_name

#validate_input_text_field()
def test_validate_input_text_field_happy_path():
    # Arrange
    string = 'Simple Description.'
    
    # Act
    result = validate_input_text_field(string)
    
    # Assert
    assert result == True

def test_validate_input_text_field_empty_string():
    # Arrange
    string = ''
    
    # Act
    result = validate_input_text_field(string)
    
    # Assert
    assert result == 'Enter at least 3 characters.'

def test_validate_input_text_field_more_than_50_char():
    # Arrange
    string = 'This is a very long description which is not valid for this program.'
    
    # Act
    result = validate_input_text_field(string)
    
    # Assert
    assert result == 'Enter up to 50 characters.'
    
def test_validate_input_text_field_not_string():
    # Arrange
    string = ['String']
    
    # Act
    result = validate_input_text_field(string)
    
    # Assert
    assert result == False


#validate_input_amount()
def test_validate_input_amount_happy_path():
    # Arrange
    amount = '5000.27'
    
    # Act
    result = validate_input_amount(amount)
    
    # Assert
    assert result == True

def test_validate_input_amount_negative():
    # Arrange
    amount = '-5000.27'
    
    # Act
    result = validate_input_amount(amount)
    
    # Assert
    assert result == 'Amount must be greater than 0.'

def test_validate_input_amount_invalid():
    # Arrange
    amount = 'One Hundred.27'
    
    # Act
    result = validate_input_amount(amount)
    
    # Assert
    assert result == 'Enter a valid amount.'

def test_validate_input_amount_more_than_two_decimals():
    # Arrange
    amount = '5000.272'
    
    # Act
    result = validate_input_amount(amount)
    
    # Assert
    assert result == 'No more than two decimals.'

def test_validate_input_amount_empty():
    # Arrange
    amount = ''
    
    # Act
    result = validate_input_amount(amount)
    
    # Assert
    assert result == 'Enter a valid amount.'


#validate_date()
def test_validate_date_happy_path():
    # Arrange
    date = '2026-12-11'
    
    # Act
    result = validate_date(date)
    
    # Assert
    assert result == True

def test_validate_date_invalid_format():
    # Arrange
    date = '2026-15-33'
    
    # Act
    result = validate_date(date)
    
    # Assert
    assert result == 'Enter a valid format date (yyyy-mm-dd).'

def test_validate_date_future_date():
    # Arrange
    date = '2036-12-11'
    
    # Act
    result = validate_date(date)
    
    # Assert
    assert result == 'Date can not be in the future.'

def test_validate_date_empty():
    # Arrange
    date = ''
    
    # Act
    result = validate_date(date)
    
    # Assert
    assert result == 'Enter a valid format date (yyyy-mm-dd).'


#validate_file_name()
def test_validate_file_name_happy_path():
    # Arrange
    file_name = 'test'
    
    # Act
    result = validate_file_name(file_name)
    
    # Assert
    assert result == True

def test_validate_file_name_invalid_with_special_char():
    # Arrange
    file_name = 'test/'
    
    # Act
    result = validate_file_name(file_name)
    
    # Assert
    assert result == False

def test_validate_file_name_with_space_char():
    # Arrange
    file_name = 'test 1'
    
    # Act
    result = validate_file_name(file_name)
    
    # Assert
    assert result == True

def test_validate_file_name_empty():
    # Arrange
    file_name = ''
    
    # Act
    result = validate_file_name(file_name)
    
    # Assert
    assert result == False