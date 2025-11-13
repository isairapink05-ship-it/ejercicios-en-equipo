"""Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista, pregunte al usuario la nota que ha sacado en cada asignatura, y después las muestre por pantalla con el mensaje En has sacado donde es cada una des las asignaturas de la lista y cada una de las correspondientes notas introducidas por el usuario."""

# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = [] # Lista para almacenar las notas

# Preguntar al usuario la nota de cada asignatura
for asignatura in asignaturas:
    nota = input(f"¿Qué nota has sacado en {asignatura}?: ") 
    notas.append(nota) # Agregar la nota a la lista de notas

# espacio para separar la entrada de la salida
print("\n")

# Mostrar las asignaturas con sus correspondientes notas   
print("ESTAS SON LAS NOTAS OBTENIDAS:")
for i in range(len(asignaturas)):
    print(f"En {asignaturas[i]} has sacado: {notas[i]}")
