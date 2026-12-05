def linear_search(my_list, target):
    for item in my_list: # O(n)
        if item == target: # O(1)
            return True # O(1)
    return False # O(1)

def binary_search(my_list, target):
    low = 0 # O(1)
    high = len(my_list) - 1 # O(1)
    while low <= high: # O(log n)
        mid = (low + high) // 2 # O(1)
        if my_list[mid] == target: # O(1)
            return True # O(1)
        elif my_list[mid] < target: # O(1)
            low = mid + 1 # O(1)
        else:
            high = mid - 1 # O(1)
    return False

# Cual es la complejidad de cada algoritmo?
# Algoritmo 1: Complejidad O(n)
# Algoritmo 2: Complejidad O(log n)

# En que condiciones conviene usar cada uno?
# Si la lista esta ordenada conviene usar binary_search() ya que en cada iteracion, corta el recorrido a la mitad.

# Que pasa si la lista no esta ordenada?
# Si la lista no esta ordenada, conviene utilizar linear_search() ya que no se puede determinar si target esta en un determinado sector de la lista.