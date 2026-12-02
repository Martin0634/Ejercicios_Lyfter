class StudentGrades:
    def __init__(self, math_grade, spanish_grade, english_grade, science_grade):
        self.math_grade = math_grade
        self.spanish_grade = spanish_grade
        self.english_grade = english_grade
        self.science_grade = science_grade
        
    def show_grades(self):
        print(f"Math grade: {self.math_grade}")
        print(f"Spanish grade: {self.spanish_grade}")
        print(f"English grade: {self.english_grade}")
        print(f"Science grade: {self.science_grade}")
    
    def value_numbers(func):
        def wrapper(self, *args):
            print("Validating parameter values are actually numbers.")
            flag = False
            for arg in args:
                if not isinstance(arg, (int, float)):
                    flag = True
            if flag:
                raise ValueError(f"All values must be numbers.")
            else:
                func(self, *args)
                print("All data updated.")
        return wrapper
    
    @value_numbers
    def update_grades(self, new_math_grade, new_spanish_grade, new_english_grade, new_science_grade):
        self.math_grade = new_math_grade
        self.spanish_grade = new_spanish_grade
        self.english_grade = new_english_grade
        self.science_grade = new_science_grade

def main():
    student = StudentGrades(
        math_grade = 72,
        spanish_grade = 79,
        english_grade = 83,
        science_grade = 91
    )
    
    student.show_grades()
    
    try:
       student.update_grades('Noventa', 50, 72, 63)
    except ValueError as err:
        print(f"Can't upload grades. {err}")

if __name__ == '__main__':
    main()