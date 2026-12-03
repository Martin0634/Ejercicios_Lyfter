def print_all_pairs(my_dict): 
    for key1 in my_dict: # O(n)
        for key2 in my_dict: #O(n^2)
            print(f"{key1}-{key2}") #O(1)

# Cual es la complejidad temporal?
# La complejidad temporal es exponencial: O(n^2)

# Cuanto dura si hay 1 millon de claves?
# Duraria 1000000 * 1000000 de iteraciones.