#Pedir una nota y clasificarla así: menor que 3 reprobado, entre 3 y 4 aprobado, 
#mayor que 4 excelente. 
# Utilice float por que las notas tienen decimales

nota = float(input("Ingresa la nota obtenida: "))#Le decimos al usuari oque ingrese su nota

if nota < 3:
    print("Resultado: Reprobado")# el mensaje aparecera en pantalla si la nota es menor que 3
elif nota >= 3 and nota <= 4:
    print("Resultado: Aprobado")# el mensaje aparecera en pantalla si la nota es de 3 y menor que 4 
elif nota == 4:
    print("Resultado: Excelente") # el mensaje aparecera en pantalla si la nota es 4 
else:
    print("Nota no válida")# el mensaje aparecera en pantalla si se ingreso un dato no valido 