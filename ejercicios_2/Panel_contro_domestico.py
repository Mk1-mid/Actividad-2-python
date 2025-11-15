luces=False
calefaccion=False
noche=int(input("¿Es de noche? (1: Sí, 0: No): "))
temperatura=int(input("Ingrese la temperatura actual: "))
opt =0 
while opt!=4:
    opt = int(input("1. Encender luces\n2. Activar calefacción\n3. Ver estado\n4. Salir\nSeleccione una opción: "))
    if opt==4:
        break
    elif opt==1 and noche == 1 :
        luces=True
        print("luces encendidas")
    elif opt==2 and luces==True and temperatura<18:
        calefaccion=True
        print("calefacción activada")
    elif opt==3:
        print(f"este es el estado de la casa \n temperatura {temperatura} \n luces {'encendidas' if luces else 'apagadas'} \n calefacción {'activada' if calefaccion else 'desactivada'}")