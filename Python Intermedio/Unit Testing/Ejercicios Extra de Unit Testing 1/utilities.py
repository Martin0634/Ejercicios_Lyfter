def sum_nums(nums_list):
    if not nums_list:
        raise ValueError("Empty list.")
    
    result = 0
    for item in nums_list:
        if not isinstance(item, (int,float)):
            raise TypeError("Not all element are valid numbers.")
        result += item
    return result

def avg_grades(grades_list):
    if not grades_list:
        raise ValueError("Empty list.")
    
    total_grades_sum = 0
    for item in grades_list:
        if item < 0:
            raise ValueError("Grades can not be less than 0.")
        
        if item > 100:
            raise ValueError("Grades can not be greater than 100.")
        
        if not isinstance(item, (int, float)):
            raise TypeError("Grades must be valid numbers.")
        
        total_grades_sum += item
    
    avg_result = total_grades_sum / len(grades_list)
    return avg_result

def rectangle_area(width, height):
    if width < 0 or height < 0:
        raise ValueError("Measures must be greater than 0.")
    
    if not isinstance(width, (int, float)) or not isinstance(height, (int, float)):
        raise TypeError("Measures must be a valid number.")
    
    return width * height