si=0
no=0
edad=1
while edad>0:
    edad=int(input("cuantos años tienes? "))
    if edad >0:
        respuesta=input("te gusta programar?(si/no)").lower().strip()
        match respuesta:
            case "si":
                si+=1
            case "no":
                no+=1
            case _:
                print("respuesta invalida")
print (f"total si:{si}")
print (f"total no:{no}")