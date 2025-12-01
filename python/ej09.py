def invertir_cadena(cadena):
    return cadena[::-1]

texto_original = input("Ingresa una palabra: ")


print(f"El texto invertido es {invertir_cadena(texto_original)}")