precio_Total = 0

for i in range(3):
    precio = float(input("Ingrese el precio del producto: "))
    precio_Total = precio_Total+precio
igv = precio_Total*18/100
print(f"El monto total es: {precio_Total} -> Monto base: {precio_Total-igv} +  igv: {igv} ")


