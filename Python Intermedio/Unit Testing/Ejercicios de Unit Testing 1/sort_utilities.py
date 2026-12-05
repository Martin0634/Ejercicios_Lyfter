def bubble_sort(my_list):
    if not isinstance(my_list, (list)):
        raise TypeError("Parameter is not a list.")
    if len(my_list) == 0:
        raise ValueError("Empty list.")
    print(my_list)
    swaps = 0
    loops = 0
    steps = 0
    for i in range(len(my_list) - 1):
        steps += 1
        swap_flag = False
        for j in range(len(my_list) - 1 - i):
            loops += 1
            if (my_list[j] > my_list[j+1]):
                swap_flag = True
                prev = my_list[j+1]
                next = my_list[j]
                my_list[j] = prev
                my_list[j+1] = next
                swaps += 1
        if not swap_flag:
            break
    print(f"Steps: {steps}")
    print(f"Loops: {loops}")
    print(f"Swaps: {swaps}")
    print(my_list)