def promedio_ponderado(notas, pesos):
    suma_ponderada = 0
    suma_pesos = 0
    
    for i in range(len(notas)):
        suma_ponderada += notas[i] * pesos[i]
        suma_pesos += pesos[i]
    
    if suma_pesos == 0:
        return 0
    return suma_ponderada / suma_pesos

lista_notas = []
lista_pesos = []

print("Ingrese los datos para 3 asignaturas:")

for i in range(3):
    print(f"Asignatura {i + 1}")
    nota = float(input("Nota: "))
    peso = float(input("Peso: "))
    
    lista_notas.append(nota)
    lista_pesos.append(peso)

print(f"El promedio ponderado es: {promedio_ponderado(lista_notas, lista_pesos)}")