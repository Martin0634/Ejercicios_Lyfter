import random

def reverse_bubble_sort(list):
    count = 0
    for j in range(len(list)-1):
        swap_flag = False
        for i in range(len(list)-1, 0+j, -1):
            count += 1
            current = list[i]
            next = list[i-1]
            if current < next:
                list[i-1] = current
                list[i] = next
                swap_flag = True
            print(f"Iteration {count}: {j+1}:{i+1} \n{list}\n")
        count += 1
        if not swap_flag:
            return

def generate_list(number):
    new_list = []
    for i in range(number):
        new_list.append(random.randint(-99, 99))
    return new_list

def main():
    my_test_list = [18, -11, 68, 6, 32, 53, -2]
    reverse_bubble_sort(my_test_list)
    reverse_bubble_sort(generate_list(15))
    

if __name__ == '__main__':
    main()