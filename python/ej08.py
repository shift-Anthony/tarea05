def es_primo(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

while True:
    entrada = input("Ingresa un número para verificar (o escribe 'salir' para terminar): ")
    if entrada == "salir":
        print("Programa terminado.")
        break
    numero = int(entrada)
    
    if es_primo(numero):
        print(f"El número {numero} es primo.")
    else:
        print(f"El número {numero} no es primo. ")