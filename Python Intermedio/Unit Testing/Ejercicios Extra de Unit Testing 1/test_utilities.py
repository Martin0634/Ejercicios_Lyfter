import unittest
from utilities import sum_nums, avg_grades, rectangle_area
import random
import statistics

class TestSumNums(unittest.TestCase):
    def test_sum_nums_happy_path(self):
        # Arrange
        nums_list = [random.randint(0,100) for _ in range(10)]
        
        # Act
        result = sum_nums(nums_list)
        expected = sum(nums_list)
        
        # Assert
        self.assertEqual(result, expected)
    
    def test_sum_nums_happy_path(self):
            # Arrange
            nums_list = [0 for _ in range(10)]
            print(nums_list)
            
            # Act
            result = sum_nums(nums_list)
            expected = sum(nums_list)
            
            # Assert
            self.assertEqual(result, expected)
    
    def test_sum_nums_empty_list(self):
        # Arrange
        nums_list = []
        
        # Act and Assert
        self.assertRaises(ValueError, sum_nums, nums_list)
    
    def test_sum_nums_not_num_elements(self):
        # Arrange
        nums_list = [1, 2, 'Three', 4, 5]
        
        # Act and Assert
        self.assertRaises(TypeError, sum_nums, nums_list)


class TestAvgGrades(unittest.TestCase):
    def test_avg_grades_happy_path(self):
        # Arrange
        grades_list = [random.randint(0,100) for _ in range(10)]
        
        # Act
        result = avg_grades(grades_list)
        expected = statistics.mean(grades_list)
        
        # Assert
        self.assertEqual(result, expected)
    
    def test_avg_grades_less_than_0(self):
        # Arrange
        grades = [72, 87, -1, 0]
        
        #Act and Assert
        self.assertRaisesRegex(ValueError, 'Grades can not be less than 0.', avg_grades, grades)
    
    def test_avg_grades_less_than_0(self):
        # Arrange
        grades = [72, 187, 10, 0]
        
        # Act and Assert
        self.assertRaisesRegex(ValueError, 'Grades can not be greater than 100.', avg_grades, grades)
    
    def test_avg_grades_not_number_element(self):
        # Arrange
        grades = [72, 'fifty', 10, 0]
        
        #Act and Assert
        self.assertRaises(TypeError, avg_grades, grades)

class TestRectangleArea(unittest.TestCase):
    def test_rectangle_area_happy_path(self):
        # Arrange
        width = 5
        height = 7
        
        # Act
        result = rectangle_area(width, height)
        expected = 35
        
        # Assert
        self.assertEqual(result, expected)
    
    def test_rectangle_area_less_than_0_width(self):
        # Arrange
        width = -5
        height = 7
        
        # Act and Assert
        self.assertRaises(ValueError, rectangle_area, width, height)
    
    def test_rectangle_area_less_than_0_height(self):
        # Arrange
        width = 5
        height = -7
        
        # Act and Assert
        self.assertRaises(ValueError, rectangle_area, width, height)
    
    def test_rectangle_area_not_number_width(self):
        # Arrange
        width = 'five'
        height = 7
        
        # Act and Assert
        self.assertRaises(TypeError, rectangle_area, width, height)
    
    def test_rectangle_area_not_number_height(self):
        # Arrange
        width = 5
        height = 'seven'
        
        # Act and Assert
        self.assertRaises(TypeError, rectangle_area, width, height)

if __name__ == '__main__':
    unittest.main()