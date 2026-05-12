# Crear un algoritmo que pida tres lados y verificar si forman un triángulo. 

#Le pedimos al usuario que ingrese la longitud de los tres lados 
a = float(input("Ingresa la longitud del lado A: "))
b = float(input("Ingresa la longitud del lado B: "))
c = float(input("Ingresa la longitud del lado C: "))

# Verificamos la propiedad de la desigualdad triangular
if (a + b > c) and (a + c > b) and (b + c > a): # se utiliza and para asegurarme que las condiciones sean verdaderas
    print("si es posible formar un triangulo con estas medidas.")#Aparecera el mensaje en pantalla si con las medidas se puede formar un triangulo
else:
    print("No es posible formar un triángulo con esas medidas.")#Aparecera el mensaje en pantalla si con las medidas no se puede formar un triangulo