#Pedir un número por teclado y mostrar si es positivo, negativo o es cero (0).
#use float por si el usuario ingresa numeros decimales
#Le pedimos al usuario que ingrese un numero
numero = float(input("Ingresa un numero: "))

if numero > 0: # indica que si el numero es mayor que cero es positivo 
    print("El numero ingresado es positivo.")#El mensaje aparecera en pantalla si el numero es positivo 
elif numero < 0: # indica que si el numero es menor que cero es negativo 
    print("El numero ingresado es negativo,")# El mensaje aparrcera en pantalla si el numero es negativo 
else: 
    print("El numero ingresado es cero (0).")# El mensaje aparecera en pantalla si el numero que ingreso es cero 