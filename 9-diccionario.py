# en funcion del nombre del mes quiero que me diga
# a que numero corresponde 
# por ej, agosto --> 8

calendario = {
  'enero': '1',
  'febrero': '2',
  'marzo': '3', 
  'abril': '4',
  'mayo': '5',
  'junio': '6',
  'julio': '7',
  'agosto': '8',
  'septiembre': '9',
  'octubre': '10',
  'noviembre': '11',
  'diciembre': '12'
 }
mes = input("ingrese el nombre del mes: ").lower()

if mes in calendario:
 print(f'el mes que digito es de numero: {calendario[mes]}')
else:
 print("el mes ingresado no existe")

# swapped_dict = {value: key for key, value in calendario.items()}
# print(swapped_dict)

