#. Crear un algoritmo que permita calcular el salario de un empleado así: a. Si trabaja mas de 40 horas de la hora 41 en adelante se cuenta como hora extra 
#b. El sistema debe permitir ingresar el nombre del empleado, cantidad de horas laboradas y el precio de la hora.  c. La hora extra se paga al doble.

# Se le pide al usuario los datos
nombre = input("Ingrese el nombre del empleado: ")
horas = float(input("Ingrese la cantidad de horas laboradas: "))
precio_hora = float(input("Ingrese el precio de la hora: "))

if horas > 40:
    # Calculamos cuántas extras hizo
    horas_extras = horas - 40
    # Las primeras 40 se pagan normal
    pago_normal = 40 * precio_hora
    # Las extras se pagan al doble (precio_hora * 2)
    pago_extra = horas_extras * (precio_hora * 2)
    salario_total = pago_normal + pago_extra
    
    print(f"Empleado: {nombre}")
    print(f"Horas extras detectadas: {horas_extras}")
    print(f"El salario total con extras es: ${salario_total}")
else:
    # Si trabajó 40 o menos, el cálculo es directo
    salario_total = horas * precio_hora
    print(f"Empleado: {nombre}")
    print(f"No hubo horas extras.")
    print(f"El salario total es: ${salario_total}")