while True:
    entrada = input("Ingrese un número: ")
    es_numero_valido = True
    for caracter in entrada:
        if caracter not in "0123456789":
            es_numero_valido = False
            print("Formato no valido")
            break
    if es_numero_valido:
        numero = int(entrada)
        if numero > 0:
            break
        else:
            print("El numero es negativo")
suma = 0
for i in range(2, numero + 1, 2):
    suma += i
print(f"La suma de los números pares desde 1 hasta {numero} es: {suma}")