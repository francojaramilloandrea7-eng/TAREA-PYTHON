#. Crear un algoritmo que permita validar usuario y contraseña (usuario = “admin”, contraseña = 12345) 
# El usuario es texto (string), la contraseña es número (int)
#Le pedimos al usuario que ingrese su usuario y contraseña
usuario_ingresado = input("Ingresa el nombre de usuario: ")
clave_ingresada = int(input("Ingresa la contraseña numérica: "))

# Definimos los datos correctos
usuario_correcto = "admin"
clave_correcta = 12345

# Validamos ambos datos con 'and'
if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
    print("Acceso concedido. ¡Bienvenido, administrador!")
else:
    print("Acceso denegado. Usuario o contraseña incorrectos.")#El mensaje aparecera en caso de que los datos ingresados no sean validos 