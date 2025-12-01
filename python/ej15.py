inventario = {}

while True:
    print("1. Agregar o actualizar producto")
    print("2. Mostrar inventario completo")
    print("3. Buscar producto")
    print("4. Salir")
    
    opcion = input("Elija una opción: ")
    
    if opcion == "1":
        nombre = input("Ingrese el nombre del producto: ")
        cantidad = int(input(f"Ingrese la cantidad de {nombre}: "))
        inventario[nombre] = cantidad
        print("Inventario actualizado.")
        
    elif opcion == "2":
        print("Inventario:")
        if not inventario:
            print("El inventario está vacío.")
        else:
            for producto, cant in inventario.items():
                print(f"- {producto}: {cant}")            
    elif opcion == "3":
        producto = input("Ingrese el nombre del producto a buscar: ")
        resultado = inventario.get(producto)
        if resultado is not None:
            print(f"La cantidad de '{producto}' es: {resultado}")
        else:
            print("El producto no existe en el inventario.")       
    elif opcion == "4":
        print("Salir")
        break
    else:
        print("Opción inválida, intente de nuevo.")