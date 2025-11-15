num_1=int(input("Digite el primer número: "))
num_2=int(input("Digite el segundo número: "))
num_3=int(input("Digite el tercer número: "))
# Los tres positivos
if num_1 > 0 and num_2 > 0 and num_3 > 0:
    print("Los 3 son positivos")
elif num_1 < 0 or num_2 < 0 or num_3 < 0:
    print("Al menos uno es negativo")
if (num_1 == 0 and num_2 != 0 and num_3 != 0) or (num_1 != 0 and num_2 == 0 and num_3 != 0) or (num_1 != 0 and num_2 != 0 and num_3 == 0):
    print("Exactamente uno es cero")