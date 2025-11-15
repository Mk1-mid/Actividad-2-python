nombres = []
duplicados = []
while True:
    nombre = input("Escribe un nombre (o 'FIN' para terminar): ").lower().strip()
    if nombre == "fin":
        break
    if nombre and len(nombre) > 0:  
        if nombre in nombres:
            if nombre not in duplicados: 
                duplicados.append(nombre)
        else:
            nombres.append(nombre)
print(f"Total de nombres ingresados: {len(nombres)}")
print(f"Nombres registrados: {nombres}")
if duplicados:
    print(f"\n  Hay {len(duplicados)} nombre(s) duplicado(s):")
    print(f"Nombres duplicados: {duplicados}")
else:
    print("\n✓ No hay nombres duplicados")