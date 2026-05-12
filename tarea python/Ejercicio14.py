# Crear un sistema de login con 3 intentos, si falla las 3 veces mostrar un mensaje de usuario bloqueado. 

# Defini cuaal es las credenciales validas y cuantos intentos se pueden 
usuario_correcto = "admin"
clave_correcta = "1234"
intentos = 0

# Ciclo principal: se permite el acceso mientras no se supere el límite de 3 intentos
while intentos < 3:
    # Captura de datos proporcionados por el usuario
    user = input("Usuario: ")
    password = input("Contraseña: ")

    # se utiliza 'and' para que garantice el acceso solo si ambos datos coinciden
    if user == usuario_correcto and password == clave_correcta:
        print("¡Bienvenido al sistema!")
        break # Finaliza el ciclo inmediatamente al lograr un inicio de sesión exitoso
    else:
        # Si la combinación falla, incrementamos el contador y calculamos los intentos restantes
        intentos = intentos + 1
        oportunidades = 3 - intentos
        print(f"Datos incorrectos. Te quedan {oportunidades} intentos.")

# si el ciclo terminó por agotar los intentos y no por el 'break'
if intentos == 3:
    print("Has fallado 3 veces. USUARIO BLOQUEADO.")