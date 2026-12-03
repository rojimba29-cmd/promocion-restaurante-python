# Nombre del estudiante: Juan Fernando Rojas Martinez
# Grupo: 213022_563
# Programa: Ingenieria Electronica
# Problema 2: Promocion de productos de un restaurante

# Definir los parametros de la promocion
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 10000
DESCUENTO = 0.15


# Crear la matriz de productos
productos = [
    ["Soda italiana", "Bebidas", 12000],
    ["Jugo de naranja", "Bebidas", 9000],
    ["Jugo Hit", "Bebidas", 5000],
    ["Hamburguesa", "Comidas", 18000],
    ["Sandwich cubano", "Comidas", 15000],
    ["Cheesecake", "Postres", 11000]
]


# Funcion para calcular el precio final
def calcular_precio_final(producto, categoria, precio_base):

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        precio_final = precio_base - (precio_base * DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los resultados de la promocion
def mostrar_productos():

    print("\n========== MENU DEL RESTAURANTE ==========")
    print("Categoria objetivo:", CATEGORIA_OBJETIVO)
    print("Umbral de precio: $", UMBRAL_PRECIO)
    print("Descuento aplicado: 15%")

    print("\n{:<20} {:<12} {:<15} {:<15}".format(
        "Producto", "Categoria", "Precio base", "Precio final"
    ))

    print("-" * 65)

    for producto in productos:

        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final = calcular_precio_final(
            nombre, categoria, precio_base
        )

        print("{:<20} {:<12} ${:<14.0f} ${:<14.0f}".format(
            nombre, categoria, precio_base, precio_final
        ))


# Ejecutar el programa
if __name__ == "__main__":
    mostrar_productos()