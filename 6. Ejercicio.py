"""Escribir un programa que almacene las asignaturas de un curso (por ejemplo Matemáticas, Física, Química, Historia y Lengua) en una lista, pregunte al usuario la nota que ha sacado en cada asignatura y elimine de la lista las asignaturas aprobadas. Al final el programa debe mostrar por pantalla las asignaturas que el usuario tiene que repetir."""

# Almacenar las asignaturas en una lista
asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = [] # Lista para almacenar las notas

# Preguntar al usuario la nota de cada asignatura
for asignatura in asignaturas:
    nota = int(input(f"¿Qué nota has sacado en {asignatura}?: "))
    notas.append(nota) # Agregar la nota a la lista de notas

# Eliminar asignaturas aprobadas
asignaturas_repetir = []
for i in range(len(asignaturas)): # Recorrer las asignaturas
    if notas[i] < 70:
        asignaturas_repetir.append(asignaturas[i]) # Agregar asignatura a repetir

# Mostrar asignaturas a repetir
print("\n")
print("ASIGNATURAS QUE DEBES REPETIR:")
for asignatura in asignaturas_repetir:
    print(asignatura)   