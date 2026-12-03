import random

def validate_numbers(func):
    def wrapper(list):
        if not list:
            raise ValueError("List is empty")
        for i in list:
            if not isinstance(i, (int, float)):
                raise ValueError("All list elements must be numbers.")
        return func(list)
    return wrapper

@validate_numbers
def bubble_sort(list):
    loops = 0
    swaps = 0
    for j in range(len(list)-1):
        swap_flag = False
        for i in range(len(list)-1-j):
            loops += 1
            current = list[i]
            next = list[i+1]
            if current > next:
                swaps += 1
                list[i+1] = current
                list[i] = next
                swap_flag = True
            print(f"Iteration {j}:{i} \n{list}\n")
        
    print(f"Total iterations: {loops}")
    print(f"Total swaps: {swaps}")
    if not swap_flag:
        return

def generate_list(number):
    new_list = []
    for i in range(number):
        new_list.append(random.randint(-99, 99))
    return new_list

def main():
    my_test_list = [18, -11, '68', 6, 32, 53, -2]
    try:
        bubble_sort(my_test_list)
    except ValueError as err:
        print(f"Error. {err}")
    
    try:
        bubble_sort(generate_list(5))
    except ValueError as err:
        print(f"Error. {err}")

if __name__ == '__main__':
    main()