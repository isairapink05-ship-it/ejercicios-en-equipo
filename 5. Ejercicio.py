"""Escribir un programa que almacene en una lista los números del 1 al 10 y los muestre por pantalla en orden inverso separados por comas."""

# Lista de números del 1 al 10
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numeros.sort(reverse=True)
print(numeros) 

# Forma 2:

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numeros_inverso = numeros[::-1]
print(numeros_inverso)
