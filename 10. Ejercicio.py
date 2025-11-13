# Ejercicio 10 Escribir un programa que almacene en una lista los siguientes precios,
# 50, 75, 46, 22, 80, 65, 8, y muestre por pantalla el menor y el mayor de los precios.

print("=== Comparador de Precios ===")

precios = [50, 75, 46, 22, 80, 65, 8]

menor_precio = min(precios)
mayor_precio = max(precios)

print("\nLista de precios:", precios)
print("El precio más bajo es:", menor_precio)
print("El precio más alto es:", mayor_precio)
