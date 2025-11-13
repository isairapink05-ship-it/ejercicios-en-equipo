# Ejercicio 9 Escribir un programa que pida al usuario una palabra y muestre
# por pantalla el número de veces que contiene cada vocal.

palabra = input("Escribe una palabra: ").lower()

print("Cantidad de cada vocal:")

print("a:", palabra.count("a"))
print("e:", palabra.count("e"))
print("i:", palabra.count("i"))
print("o:", palabra.count("o"))
print("u:", palabra.count("u"))

