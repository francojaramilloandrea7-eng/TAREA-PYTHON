# Crear un algoritmo que permita solicitar la edad del usuario y determinar si es menor de 12 es infante, si tiene entre 12 y 17 es adolescente, si tiene 18 o mas es adulto. 

# Solicitar la edad al usuario
entrada = input("Introduce tu edad: ")

# Convertir la entrada a un número entero
edad = int(entrada)

# Determinar la categoría
if edad < 12:
    print("Resultado: Infante")
elif 12 <= edad <= 17:
    print("Resultado: Adolescente")
else:
    print("Resultado: Adulto")