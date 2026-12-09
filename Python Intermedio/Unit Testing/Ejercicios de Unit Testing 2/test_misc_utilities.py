from misc_utilities import sum_list, upside_down_string, count_uppercase_lowercase, string_to_list, prime_number_list
import pytest
import random

def test_sum_list_for_a_short_list():
    # Arrange
    my_list = [random.randint(-10, 10) for _ in range(5)]
    
    # Act
    result = sum_list(my_list)
    
    # Assert
    assert sum(my_list) == result

def test_sum_list_for_a_long_list():
    # Arrange
    my_list = [random.randint(-1000, 1000) for _ in range(110)]
    
    # Act
    result = sum_list(my_list)
    
    # Assert
    assert sum(my_list) == result

def test_sum_list_when_empty_list():
    # Arrange
    my_list = []
    
    # Act
    result = sum_list(my_list)
    
    # Assert
    assert result == False

def test_sum_list_when_not_all_elements_are_numbers():
    # Arrange
    my_list = [1, 'string', 2, 6]
    
    # Act and Assert
    with pytest.raises(TypeError):
        sum_list(my_list)

def test_upside_down_string_happy_path():
    # Arrange
    my_string = 'This is Python'
    
    # Act
    result = upside_down_string(my_string)
    
    # Assert
    assert result == 'nohtyP si sihT'

def test_upside_down_string_for_empty_string():
    # Arrange
    my_string = ''
    
    # Act
    result = upside_down_string(my_string)
    
    # Assert
    assert result == ''

def test_upside_down_string_for_multi_space_between_words():
    # Arrange
    my_string = 'This   is   Python'
    
    # Act
    result = upside_down_string(my_string)
    
    # Assert
    assert result == 'nohtyP   si   sihT'

def test_upside_down_string_no_argument():
    # Arrange
    my_string = None
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        upside_down_string()
        assert "No argument found." in str(error_info.value)

def test_upside_down_string_no_string_argument():
    # Arrange
    my_string = ['string']
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        upside_down_string(my_string)
        assert "Argument is not a string." in str(error_info.value)

def test_count_uppercase_lowercase_happy_path():
    # Arrange
    my_string = 'This is a great day'
    
    # Act
    result = count_uppercase_lowercase(my_string)
    
    # Assert
    assert result == True

def test_count_uppercase_lowercase_with_empty_string():
    # Arrange
    my_string = ''
    
    # Act
    result = count_uppercase_lowercase(my_string)
    
    # Assert
    assert result == False

def test_count_uppercase_lowercase_only_lower():
    # Arrange
    my_string = 'this is a great day'
    
    # Act
    result = count_uppercase_lowercase(my_string)
    
    # Assert
    assert result == True

def test_count_uppercase_lowercase_only_upper():
    # Arrange
    my_string = 'THIS IS A GREAT DAY'
    
    # Act
    result = count_uppercase_lowercase(my_string)
    
    # Assert
    assert result == True

def test_count_uppercase_lowercase_argument_not_string():
    # Arrange
    my_string = ['string']
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        count_uppercase_lowercase(my_string)
        assert "Argument is not a string." in str(error_info.value)

def test_count_uppercase_lowercase_no_argument():
    # Arrange
    my_string = None
    
    # Act and Assert
    with pytest.raises(TypeError):
        count_uppercase_lowercase(my_string)

def test_string_to_list_happy_path():
    # Arrange
    my_string = 'This-is-my-string'
    
    # Act
    result = string_to_list(my_string)
    # Assert
    assert result == ['This', 'is', 'my', 'string']

def test_string_to_list_empty_string():
    # Arrange
    my_string = ''
    
    # Act
    result = string_to_list(my_string)
    
    # Assert
    assert result == []

def test_string_to_list_one_word_string():
    # Arrange
    my_string = 'This'
    
    # Act
    result = string_to_list(my_string)
    # Assert
    assert result == ['This']

def test_string_to_list_no_argument():
    # Arrange
    my_string = None
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        string_to_list()
        assert "No argument found." in str(error_info.value)

def test_string_to_list_argument_not_string():
    # Arrange
    my_string = ['string']
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        string_to_list(my_string)
        assert "Argument is not a string." in str(error_info.value)

def test_prime_number_list_happy_path():
    # Arrange
    my_list = [1, 4, 6, 7, 13, 9, 67]
    
    # Act
    result = prime_number_list(my_list)
    
    # Assert
    assert result == [7, 13, 67]

def test_prime_number_list_empty_list():
    # Arrange
    my_list = []
    
    # Act
    result = prime_number_list(my_list)
    
    # Assert
    assert result == []

def test_prime_number_list_with_negative_number():
    # Arrange
    my_list = [1, 4, 6, -7, 13, 9, 67]
    
    # Act
    result = prime_number_list(my_list)
    
    # Assert
    assert result == [13, 67]

def test_prime_number_list_not_list_argument():
    # Arrange
    my_list = 'Numbers'
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        prime_number_list(my_list)
        assert "Argument is not a list." in str(error_info.value)

def test_prime_number_list_invalid_element():
    # Arrange
    my_string = [2, 5, 'ten', 11]
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        prime_number_list(my_string)
        assert "Not all elements are natural numbers." in str(error_info.value)

def test_prime_number_list_argument_none():
    # Arrange
    my_string = None
    
    # Act and Assert
    with pytest.raises(TypeError) as error_info:
        prime_number_list()
        assert "No argument." in str(error_info.value)