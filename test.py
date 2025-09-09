#Autor Daniel Niño
#Primera versión

#Recordar Estructuras de Control
#if, for, while, elif, switch, dowhile

#Prueba
# estructure un programa que menciones si su calificación es meritoria

def prc():
    Nota = float(input("Escriba su nota en forma numerica entre 0 y 5"))

    if(Nota>= 4.5 ):
        print("Esta nota es meritoria")
    else:print("La nota no es meritoria")

#Ejercicio 21 Escribir un programa que diga cual es el mayor y cual es el menor
def ej1():
    num1=float(input("Escribe un número"))
    num2=float(input("Escribe otro número"))

    if num1>num2:
        print(f"El {num1}es mayor al {num2}")
    else:
        print(f"El {num2}es mayor al {num1}")


#Ejercicio 20 Calcular el area del rectangulo (numeros decimales)
def ej2():
    Altura=float(input("Escribe la altura de tu rectángulo:"))
    Ancho=float(input("Escribe el ancho de tu rectángulo:"))

    Resultado=Altura*Ancho
    print(f"El Area del rectángulo es {Resultado}")


#Ejercicio 22 Numero entero e impares menores
def ej3():
    n=int(input("Escribe un número entero: "))
    print(f"Los números impares menores a {n} son: ")
    for i in range(1,n,2):
        print (i)

#Ejercicio 26
def ej4():
    valor1=int(input("Escribe un número entero: "))
    valor2=int(input("Escribe otro número entero: "))
    valor3=int(input("Escribe un último número entero: "))
    menor= min(valor1, valor2, valor3)
    mayor= max(valor3, valor2, valor1)
    print(f"El menor de los 3 es {menor}")
    print(f"El mayor de los 3 es {mayor}")


#Ejercicio18
def ej5():
    entero=int(input("Ingrese un entero para realizar la suma de los siguientes 100 números: "))
    suma=0
    for i in range(1,101):
        suma += entero+i
    print(f"La suma de los siguientes 100 números de {entero} es {suma}")
ej5()

#Ejercicio 19
