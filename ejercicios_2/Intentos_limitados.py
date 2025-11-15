USUARIO = "admin"
CONTRASEÑA = "1234"

intentos = 3
acceso_exitoso = False

while intentos != 0:
    usuario = input("Digite usuario: ").strip()
    contraseña = input("Digite contraseña: ").strip()

    if usuario == "" and contraseña == "":
        print("Campos vacíos, intenta de nuevo\n")
        continue
    
    if usuario == USUARIO and contraseña == CONTRASEÑA:
        print("Acceso permitido")
        acceso_exitoso = True
        break
    else:
        intentos -= 1
        if usuario != USUARIO and contraseña != CONTRASEÑA:
            print("Usuario y contraseña incorrectos")
        elif usuario != USUARIO:
            print("Usuario incorrecto")
        else:
            print("Contraseña incorrecta")
        
        if intentos > 0:
            print(f"Intentos restantes: {intentos}\n")
if not acceso_exitoso:
    print("Intentos agotados")