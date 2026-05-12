# Calcular el precio de un producto con descuento, si el precio es mayor que 100 
#entonces el 10% de descuento, sino no tiene descuento. 

# Le pedimos al usuario que ingrese el precio del producto
precio_original = float(input("Ingresa el precio del producto: "))

if precio_original > 100:
    # Calculamos el 10% (0.10) y lo restamos
    descuento = precio_original * 0.10
    precio_final = precio_original - descuento # Calculamos el precio final 
    print(f"¡Tienes un descuento de ${descuento}!")
    print(f"El precio final a pagar es: ${precio_final}")
else:
    print("Este producto no tiene descuento.")
    print(f"El precio final a pagar es: ${precio_original}")