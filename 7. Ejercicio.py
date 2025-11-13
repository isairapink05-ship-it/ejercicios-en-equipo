#Ejercicio 7 Escribir un programa que almacene el abecedario en una lista, 
# elimine de la lista las letras que ocupen posiciones múltiplos de 3, y muestre
# por pantalla la lista resultante.

abecedario = list("abcdefghijklmnñopqrstuvwxyz")

print("Abecedario original:")
print(abecedario)

lista = []
for i in range(len(abecedario)):
    if (i + 1) % 3 != 0:
        lista.append(abecedario[i])

print("\nAbecedario sin las letras en posiciones múltiplos de 3:")
print(lista)

