from datetime import datetime

class User:
    def __init__(self, date_of_birth):
        self.date_of_birth = date_of_birth
        self._age = self.get_age(self.date_of_birth)
    
    @property
    def age(self):
        return self._age
    
    def get_age(self, date_of_birth):
        current_year = datetime.now().year
        current_month = datetime.now().month
        current_day = datetime.now().day
        user_yob = f"{date_of_birth[len(date_of_birth)-4]}{date_of_birth[len(date_of_birth)-3]}{date_of_birth[len(date_of_birth)-2]}{date_of_birth[len(date_of_birth)-1]}"
        user_dob = f"{date_of_birth[len(date_of_birth)-7]}{date_of_birth[len(date_of_birth)-6]}"
        user_mob = f"{date_of_birth[len(date_of_birth)-10]}{date_of_birth[len(date_of_birth)-9]}"
        user_age = int(current_year) - int(user_yob)
        if int(current_month) < int(user_mob):
            user_age -= 1
            return user_age
        elif int(current_day) < int(user_dob):
            user_age -= 1
            return user_age
        else:
            return user_age
    
    def validate_user_age(func):
        def wrapper(self, *args):
            if (self.age) < 18:
                raise PermissionError(f"User's date of birth: {self.date_of_birth} is not valid to access Adults Only games category. You must be 18 years old or older.")
            print(f"User's date of birth: {self.date_of_birth} is valid. The Adults Only games category is displayed.")
            return func(self, *args)
        return wrapper
    
    @validate_user_age
    def show_ao_games(self):
        print("Showing Adults Only video games category.")

def main():
    user_1 = User('01/12/1982')
    try:
        user_1.show_ao_games()
    except PermissionError as err:
        print(f"Access denied. {err}")
        
    user_2 = User('01/12/2010')
    try:
        user_2.show_ao_games()
    except PermissionError as err:
        print(f"Access denied. {err}")

if __name__ == '__main__':
    main()