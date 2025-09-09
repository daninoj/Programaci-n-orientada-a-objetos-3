#Autor Daniel Niño
#Ejercicio de precios con descuento
def eje1():
    precio=int(input("Ingrese el valor de su copmpra: "))

    if precio >=50000 and precio <80000:
        precio_desc= precio*0.95
        print(f"EL precio con descuento es:{precio_desc}")
    elif precio >=80000 and precio <100000:
        precio_desc= precio*0.92
        print(f"EL precio con descuento es:{precio_desc}")
    elif precio >= 100000:
        precio_desc= precio*0.9
        print(f"EL precio con descuento es:{precio_desc}")
    else:
        print(f"Su compra no contiene descuento, precio:{precio}.")


