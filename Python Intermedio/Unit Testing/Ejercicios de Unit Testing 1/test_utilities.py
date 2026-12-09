from sort_utilities import bubble_sort
import pytest
import random


def test_bubble_sort_for_short_list():
    # Arrange
    my_short_list = [random.randint(-10, 10) for _ in range(5)]
    
    # Act
    bubble_sort(my_short_list)
    
    # Assert
    assert my_short_list == sorted(my_short_list)

def test_bubble_sort_for_long_list():
    # Arrange
    my_long_list = [random.randint(-1000, 1000) for _ in range(110)]
    
    # Act
    bubble_sort(my_long_list)
    
    # Assert
    assert my_long_list == sorted(my_long_list)

def test_bubble_sort_with_empty_list():
    # Arrange
    my_empty_list = []
    
    # Act
    result = bubble_sort(my_empty_list)
    
    # Assert
    assert result == False

def test_bubble_sort_with_not_list_type_argument():
    # Arrange
    my_not_list = 'Just a string'
    
    # Act and Assert
    with pytest.raises(TypeError):
        bubble_sort(my_not_list)