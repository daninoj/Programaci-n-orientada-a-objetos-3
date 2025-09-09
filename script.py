#Autor: Daniel Niño

# Explicar de que tarta el script

#1

texto = input("hola, número del 1 al 10")
print(texto)

#2 multiplicador

num = int(input(f"Ingrese un número: "))
for i in range(11):
	print(f"{num} x {i} = {num*i}\n")			

#3 utilizando una función obtenga el número factorial del número dado

def factorial(x):
	num=1
	for i in range(1, x+1):
		num*=i
	return num 
a=int(input("ingrese un número para sacra el factorial: "))
print(factorial(a))