numero = int(input("Ingrese un número entero: "))
suma = 0

for i in range(2, numero + 1, 2):
    suma += i

print(f"La suma de los números pares desde 1 hasta {numero} es: {suma}")