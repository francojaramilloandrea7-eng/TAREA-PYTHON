#Le pedimos al usuario que ingrese un numero entero
#utilice int por que por que si es par o impar se evalua es en numeros enteros 
numero = int( input("Ingresa un nuemro entero:"))

#Con el simbolo % se calcula el residuo de la division, dividiendo el numero entre 2
if numero % 2 == 0:
    print(f"El numero {numero}es par.")# El residuo del numero es 0
else:
    print(f"El numero {numero} es impar.")# El residuo del numero es 1
