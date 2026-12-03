import random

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
    my_test_list = [18, -11, 68, 6, 32, 53, -2]
    bubble_sort(my_test_list)
    bubble_sort(generate_list(10))
    

if __name__ == '__main__':
    main()