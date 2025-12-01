def primos_en_rango(inicio, fin):
    lista_primos = []
    
    for n in range(inicio, fin + 1):   
        if n < 2:
            continue
        es_primo = True
        
        for i in range(2, n):
            if n % i == 0:
                es_primo = False
                break
        if es_primo:
            lista_primos.append(n)
    return lista_primos


inicio = int(input("Ingresa el numero inicial: "))
final = int(input("Ingresa el numero final: "))

print(f"Los números primos entre {inicio} y {final} son:")
print(primos_en_rango(inicio, final))