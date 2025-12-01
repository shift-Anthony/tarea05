def registrar_estudiantes():
    datos = {}
    while True:
        nombre = input("Ingrese el nombre del estudiante (o 'salir' para terminar): ")     
        if nombre == "salir":
            break
        nota = float(input("Ingrese la nota: "))
        datos[nombre] = nota
    return datos

def mostrar_lista(estudiantes):
    print("Estudiantes:")
    for nombre, nota in estudiantes.items():
        print(f"{nombre}: {nota}")

def mostrar_estadisticas(estudiantes):

    notas = list(estudiantes.values())
    promedio = sum(notas) / len(notas)
    nota_maxima = max(notas)
    
    mejor_estudiante = ""
    for nombre, nota in estudiantes.items():
        if nota == nota_maxima:
            mejor_estudiante = nombre
            break
        
    print(f"Promedio de notas: {promedio}")
    print(f"Estudiante con la nota más alta: {mejor_estudiante} con {nota_maxima}")

curso = registrar_estudiantes()
mostrar_lista(curso)
mostrar_estadisticas(curso)