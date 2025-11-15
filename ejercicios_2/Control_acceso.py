nombre= input("Ingrese su nombre: ").lower()
codigo= int(input("Ingrese su código: "))
restringido= ["mateo", "marcos", "lucas", "juan"]

multiplo= codigo % 2
termina= str(codigo)[-1]

if nombre not in restringido and (multiplo == 0 or termina == "7"):
    print("acceso permitido")
else:
    print("acceso denegado")
