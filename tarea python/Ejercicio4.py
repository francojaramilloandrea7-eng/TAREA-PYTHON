#Pedir dos números y mostrar cual es mayor. 
#Le pedimos al usuario de ingrese dos numeros
num1 = float(input("Ingresa el primer numero:"))
num2 = float(input("Ingresa el segundo numero:"))

#Comparamos las dos variables, si es mayor, menor o igual
if num1 > num2:
    print(f"El primer numero ({num1}) es mayor que el segundo ({num2}).")
elif num2 > num1:
    print(f"El segundo numero ({num2})es mayor que el primero ({num1}).")
else:
    print("Los numeros son iguales.")

  