# problema: [-12938,2356,298091,18375,28301,-2938,53,-38009]

min = 999999
max = -999999

lista = [-12938,2356,298091,18375,28301,-2938,53,-38009]

for var in lista :
    if(var > max):
        max=var

        if(var < min):
            min=var
print("el valor minimo es:", min)
print("el valor maximo es:", max)



# lista = [-12938,2356,298091,18375,28301,-2938,53,-38009]
# mins = lista[0]
# maxs = lista[0]

# for var in lista :
#     if(var > maxs):
#         maxs = var

#     if(var < mins):
#         mins = var
# print("el valor minimo es:", mins)
# print("el valor maximo es:", maxs)

# print(max(lista), min(lista))
# print(sorted(lista))