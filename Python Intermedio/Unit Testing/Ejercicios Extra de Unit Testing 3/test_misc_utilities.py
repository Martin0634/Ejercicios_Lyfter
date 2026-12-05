import unittest
from unittest.mock import patch, mock_open
from misc_utilities import read_lines

class TestReadLines(unittest.TestCase):
    def test_read_lines_happy_path(self):
        # Arrange
        test_data = 'This is the first line.\nThis is the second line.\nAnd this is the third line.\n'
        
        # Act
        mock_file = mock_open(read_data = test_data)
        with patch("builtins.open", mock_file):
            lines = read_lines('students_data.csv')
        
        # Assert
        assert lines == ['This is the first line.\n', 'This is the second line.\n', 'And this is the third line.\n']
        mock_file.assert_called_once_with('students_data.csv', 'r')
    
    def test_read_lines_file_not_found(self):
        # Arrange
        file_path = 'new_file.csv'
        
        # Act and Assert
        self.assertRaises(FileNotFoundError, read_lines, file_path)

if __name__ == '__main__':
    unittest.main()