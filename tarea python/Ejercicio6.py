#Ingresar tres números y mostrar el número mayor.
#Le pedimos al usuario que ingrese los tres numeros
n1 = float(input("Ingresa el primer numero:"))
n2 = float(input("Ingresa el segundo numero:"))
n3 = float(input("Ingresa el tercer numero:"))

#comparamos el primer numero con los otros dos
if n1 >= n2 and n1 >= n3:
    mayor = n1
# si el primero no es el mayor comparamos el segundo con el tercero
elif n2 >= n1 and n2 >= n3:
    mayor = n2

# si no fue ninguno de lod dos anteriores, entonces el mayor es el tercero
else: 
    mayor = n3

print(f"El numero mayor de los 3 es: {mayor}")