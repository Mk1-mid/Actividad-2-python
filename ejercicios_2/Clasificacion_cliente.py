membresia=input("Digite el tipo de membresía (premium ,temporal, si no tiene membresia digite no): ").strip().lower()
compra=int(input("Digite el monto de la compra: "))
if compra<=0:
    print("monto invalido ")
else:
    if membresia=="premium" and compra>500:
        clasificacion="cliente premium"
    elif membresia=="temporal" or (compra>=100 and compra<=500):
        clasificacion="cliente frecuente"
    else:
        clasificacion="cliente regular"
    print(clasificacion)