import unittest
from math_utilities import divide

class TestDivide(unittest.TestCase):
    def test_divide_happy_path(self):
        # Arrange
        num_a = 10
        num_b = 2
        
        # Act
        result = divide(num_a, num_b)
        
        # Assert
        self.assertEqual(result, 5)
    
    def test_divide_by_zero(self):
        # Arrange
        num_a = 10
        num_b = 0
        
        # Act and Assert
        self.assertRaises(ValueError, divide, num_a, num_b)
    
    def test_divide_by_string(self):
        # Arrange
        num_a = 10
        num_b = '0'
        
        # Act and Assert
        self.assertRaises(TypeError, divide, num_a, num_b)
    
    def test_divide_string(self):
        # Arrange
        num_a = '10'
        num_b = 2
        
        # Act and Assert
        self.assertRaises(TypeError, divide, num_a, num_b)

if __name__ == '__main__':
    unittest.main()