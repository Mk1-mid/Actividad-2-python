edad = int(input("Ingrese su edad: "))
estudiante = input("¿Estudias? (si o no): ").lower()
trabajo = input("¿Trabajas? (si o no): ").lower()

if edad < 0:
    print("Edad no válida")
elif edad < 6:
    print("Infante")
elif 6 <= edad < 18 and estudiante == "si":
    print("Estudiante escolar")
elif 18 <= edad <= 25 and estudiante == "si":
    print("Estudiante universitario")
elif edad > 60 and trabajo == "no":
    print("Adulto mayor jubilado")
elif edad > 25 and trabajo == "si":
    print("Adulto activo")
else:
    print("No determinado")
