# determinar si el usuario, el cual 
# ingrese por pantalla su año nacimiento 
# es mayor o menor de edad 

año_usuario = int(input("ingrese el año de nacimiento: "))
año_actual = 2025

edad = año_actual - año_usuario 
mayor_edad = 18 

if (edad >= mayor_edad):
    print("el usuario tiene mayor de edad")
else:
    print("el usuario es menor de edad")