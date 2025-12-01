def contar_vocales(texto):
    texto_minuscula = texto.lower()
    total_vocales = 0
    
    detalle_vocales = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    
    for letra in texto_minuscula:
        if letra in "aeiou":
            total_vocales += 1
            detalle_vocales[letra] += 1
    return total_vocales, detalle_vocales

entrada = input("Ingresa una cadena de texto: ")


total, desglose = contar_vocales(entrada)

print(f"Número total de vocales: {total}")
print("Conteo por tipo:")
for vocal, cantidad in desglose.items():
    print(f"{vocal}: {cantidad}")