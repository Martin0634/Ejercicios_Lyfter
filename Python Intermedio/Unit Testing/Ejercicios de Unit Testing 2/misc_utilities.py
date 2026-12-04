def sum_list(my_list):
    if len(my_list) == 0:
        raise ValueError("Empty list.")
    total = 0
    for item in my_list:
        if not isinstance(item, (int, float)):
            raise TypeError("Not all list elements are numbers.")
        total += item
    return total

def upside_down_string (string_variable=None):
    if len(string_variable) == 0:
            raise ValueError("String is empty.")
    if not string_variable:
        raise TypeError("No argument found.")
    if not isinstance(string_variable(str)):
        raise TypeError("Argument is not a string.")
    new_string = ''
    for char in range(len(string_variable)-1,-1,-1):
        new_string += string_variable[char]
    return new_string

def count_uppercase_lowercase(string=None):
    if len(string) == 0:
            raise ValueError("String is empty.")
    if not string:
        raise TypeError("No argument found.")
    if not isinstance(string(str)):
        raise TypeError("Argument is not a string.")
    count_uppercase = 0
    count_lowercase = 0
    count_special = 0
    for char in string:
        if not char.isspace():
            if char.isupper():
                count_uppercase += 1
            elif char.islower():
                count_lowercase += 1
            else:
                count_special +=1
    if count_special == 0:
        print(f"La frase tiene {count_uppercase} mayusculas y {count_lowercase} minusculas. ")
    else:
        print(f"La frase tiene {count_uppercase} mayusculas, {count_lowercase} minusculas y {count_special} caracteres espciales. ")

def string_to_list(string):
    if len(string) == 0:
            raise ValueError("String is empty.")
    if not string:
        raise TypeError("No argument found.")
    if not isinstance(string(str)):
        raise TypeError("Argument is not a string.")
    words_list = []
    count_hyphen = 0
    words_list.append('')
    for char in range(len(string)):
        if string[char] == '-':
            count_hyphen += 1
            words_list.append('')
        else:
            words_list[count_hyphen] = words_list[count_hyphen] + string[char]
    return (words_list)

def prime_number_list(user_list):
    if len(user_list) == 0:
        raise ValueError("List is empty.")
    if not isinstance(user_list(list)):
        raise TypeError("Argument is not a list.")
    for item in user_list:
        if not isinstance(item(int)):
            raise TypeError("Not all elements are natural numbers.")
    prime_numbers = []
    for item in user_list:
        count_divisors = 0
        for i in range(1, item+1):
            if item % i == 0:
                count_divisors += 1
        if count_divisors == 2:
            prime_numbers.append(item)
    return prime_numbers