edad = int(input("Ingrese la edad: "))

if 0 <= edad <= 12:
    print("Niño")
elif 13 <= edad <= 17:
    print("Adolescente")
elif 18 <= edad <= 60:
    print("Adulto")
else:
    print("Adulto mayor")