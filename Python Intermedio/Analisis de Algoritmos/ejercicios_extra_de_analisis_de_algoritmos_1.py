#version 1
def manual_add(number):
    result = 0 #O(1)
    for i in range(1, number + 1): #O(n)
        result += i #O(1)
    return result #O(1)

#version 2
def add_formula(number):
    return number * (number + 1) // 2 #O(1)

#Cual es la complejidad de cada version?
# version 1: O(n)
# version 2: O(1)

#Que version usaria si numbre = 1000000000? Por que?
# Usaria la version2 ya que al utilizar la version1 el ciclo se ejecutaria 1000000000 +1 veces, demorando considerablemente mucho mas.
# La version2 ofrece una solucion eficiente del mismo problema