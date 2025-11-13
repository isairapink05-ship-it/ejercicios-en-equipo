"""Escribir un programa que pregunte al usuario los números ganadores de la lotería primitiva, los almacene en una lista y los muestre por pantalla ordenados de menor a mayor."""

print("Introduce los números ganadores de la lotería primitiva (6 números entre 1 y 49).")
print("\n")

# Solicitar los números ganadores al usuario y almacenarlos en una lista
numeros_ganadores = []
for i in range(6): # Bucle para solicitar 6 números
    numero = int(input(f"Introduce el número ganador {i + 1}: ")) # Solicitar número al usuario
    while numero < 1 or numero > 49: # Validar que el número esté entre 1 y 49
        print("Número inválido. Debe estar entre 1 y 49.")
        numero = int(input(f"Introduce el número ganador {i + 1}: ")) # Solicitar número nuevamente
    numeros_ganadores.append(numero) # Añadir número a la lista

# Ordenar la lista de números ganadores de menor a mayor
numeros_ganadores.sort()
print("Números ganadores ordenados:", numeros_ganadores)
