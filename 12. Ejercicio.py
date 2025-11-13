# Ejercicio 12 Escribir un programa que pregunte por una muestra de números, 
# separados por comas, los guarde en una lista y muestre por pantalla su media y desviación
# típica.

entrada = input("Introduce los números separados por comas: ")

numeros = [float(x) for x in entrada.split(",")]

for n in numeros:
    suma = suma + n
media = suma / len(numeros)

suma_cuadrados = 0
for n in numeros:
    suma_cuadrados = suma_cuadrados + (n - media) ** 2
desviacion = (suma_cuadrados / len(numeros)) ** 0.5

print("La media de los números es:", media)
print("La desviación típica es:", desviacion)

