edad = int(input("Ingrese su edad: "))
licencia = input("¿Tiene licencia de conducir? (si o no): ").lower()
vehiculo = input("¿Tiene vehículo propio? (si o no): ").lower()
prestamo=input("¿Puede obtener un vehículo prestado? (si o no): ").lower()

if edad>=18 and licencia=="si" and (vehiculo =="si" or prestamo=="si"):
        print("puedes participar en la carrera")
else:
        print("No puedes participar en la carrera")