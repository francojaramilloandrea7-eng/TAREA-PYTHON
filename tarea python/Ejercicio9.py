# Pedir un número del 1 al 7 y mostrar el día de la semana. 

# Le pedimos al usuario que ingrese un nuemero 
dia = int(input("Ingresa un número del 1 al 7: "))

# Colocamos el los respectivos numeros para cada dia de la semana
if dia == 1:
    print("El día es Lunes")
elif dia == 2:
    print("El día es Martes")
elif dia == 3:
    print("El día es Miércoles")
elif dia == 4:
    print("El día es Jueves")
elif dia == 5:
    print("El día es Viernes")
elif dia == 6:
    print("El día es Sábado")
elif dia == 7:
    print("El día es Domingo")
else:
    print("Número inválido. Por favor, ingresa un número entre 1 y 7.")# El mensaje aparecera en pantalla en caso de que el numero ingresado no sea valido 