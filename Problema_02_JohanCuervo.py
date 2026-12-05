# Nombre del estudiante: Johan Alexander Cuervo Beltrán
# Grupo: 213022_542
# Programa: Ingeniería de Telecomunicaciones

# Evaluación Final POA
# PROBLEMA 2 - PROMOCIÓN MENÚ RESTAURANTE: Un restaurante gestiona su menú mediante una matriz con el siguiente formato: 
# [Nombre del producto, Categoría, Precio base]
# Se requiere implementar una funcionalidad que aplique una promoción a ciertos productos del menú.


# Constantes de la promoción
DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Plato Fuerte"
UMBRAL_PRECIO = 20000

# Matriz del menú
menu = [
    ["Hamburguesa Especial", "Plato Fuerte", 25000],
    ["Pizza Personal", "Plato Fuerte", 28000],
    ["Gaseosa 350 ml", "Bebida", 7000],
    ["Jugo Natural", "Bebida", 8000],
    ["Helado", "Postre", 12000],
    ["Brownie", "Postre", 15000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if (categoria == CATEGORIA_OBJETIVO) and (precio_base > UMBRAL_PRECIO):
        return precio_base * (1 - DESCUENTO), True
    else:
        return precio_base, False


# Variables de control
i = 0
contador_descuentos = 0
ahorro_total = 0

print("=" * 60)
print("          MENÚ DEL RESTAURANTE")
print("=" * 60)

# Recorrer la matriz
while i < len(menu):

    nombre = menu[i][0]
    categoria = menu[i][1]
    precio_base = menu[i][2]

    # Validación de datos
    if precio_base <= 0 or categoria == "":

        print(f"\nError en los datos del producto: {nombre}")

    else:

        precio_final, promocion_aplicada = calcular_precio_final(
            categoria,
            precio_base
        )

        # Actualizar estadísticas
        if promocion_aplicada:

            contador_descuentos += 1

            ahorro_total += (
                precio_base - precio_final
            )

            estado = "Promoción aplicada"

        else:

            estado = "Sin promoción"

        # Mostrar información del producto
        print("\n----------------------------------------")
        print("Producto:", nombre)
        print("Categoría:", categoria)
        print("Precio base: $", format(precio_base, ","))
        print("Precio final: $", format(round(precio_final), ","))
        print("Estado:", estado)

    i += 1


# Resumen final
print("\n" + "=" * 60)
print("RESUMEN DE LA PROMOCIÓN")
print("=" * 60)

print("Productos con descuento:", contador_descuentos)
print("Ahorro total generado: $", format(round(ahorro_total), ","))

print("\nProceso finalizado correctamente.")
