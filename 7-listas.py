# 1 2 3 4 5 6 7 8 9 10 11 12 13 
# lista =[1002, 32, 12, 1, 32, 2, 3, 4, 5, 6, 7, 8, 9]

# lista.pop(10)

# print(lista)

# conjunto = set(lista)
# print(sorted(lista))
# lista = list(conjunto)
# print(sorted(lista))

# validar si en la siguiente lista existen dos numero
# continuos que su suma de el valor de target 

# 1 2 3 4 5 6 7 8 9 10 11 12 13 
lista =[1002, 32, 12, 1, 32, 2, 3, 4, 5, 6, 7, 8, 9]
target = 12

posiciones = len(lista) -1
# print(posiciones[14])

cumple = False
for pos in range(0, posiciones):
    for prx in range(pos + 1, posiciones):
    #  suma = lista[pos] + lista[pos + 1]
     suma = lista[pos] + lista[prx]
    # print(suma)
    if (suma == target):
        cumple = True
        # print("el valor de la posicion", pos, "y la posicion", pos + 1, "dan igual al target")
        print("el valor de la posicion", pos, "y la posicion", pos + prx, "dan igual al target")
        break
if (not cumple):
    print("ningunos de los valore suman lo del target")