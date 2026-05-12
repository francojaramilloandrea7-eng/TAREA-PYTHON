# Pedir un número y mostrar si es negativo o positivo. 
# le pedimos al usuario que ingrese un numero por teclado 
#lo convertimos a decimal utilizando (float)
numero = float(input("Ingresa un nuemro:"))

#le decimos cuales son las condiciones que debe de tener 
if numero > 0:
    print("El nuemro es positivo")
elif numero < 0:
    print("El numero es negativo")
else:
    print("El numero es cero")
