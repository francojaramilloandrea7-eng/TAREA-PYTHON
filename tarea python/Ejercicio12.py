# Crear un algoritmo que permita determinar si un número esta entre 10 y 50 

#Le pedimos al usuario que ingrese un numero 
numero = float(input("Ingresa un número para verificar el rango: "))

# Use 'and' para que deba cumplir ambas condiciones obligatoriamente
#Identificamos cual es el rango del numero
if numero >= 10 and numero <= 50:
    print(f"El número {numero} está dentro del rango (10-50).") #El mensaje aparecera en pantalla si el numero esta en el rango (10-50)
else:
    print(f"El número {numero} está fuera del rango.")#El mensaje aparecera en pantalla si el numero no esta dentro de este rango 