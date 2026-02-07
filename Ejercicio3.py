# Datos de entrada
inventario = [
    {"producto": "Laptop", "categoria": "Electrónica", "stock": 5},
    {"producto": "Mouse", "categoria": "Electrónica", "stock": 25},
    {"producto": "Silla", "categoria": "Muebles", "stock": 2},
    {"producto": "Escritorio", "categoria": "Muebles", "stock": 0}
]

# 1. Crear un diccionario donde la clave sea la categoría y el valor una lista de productos.
categorias = {}
for item in inventario:
    categoria = item["categoria"]
    producto = item["producto"]
    if categoria not in categorias:
        categorias[categoria] = []
    categorias[categoria].append(producto)

print("Diccionario por categorías:")
print(categorias)

# 2. Obtener un conjunto de productos agotados.
agotados = {item["producto"] for item in inventario if item["stock"] == 0}
print("\nProductos agotados:")
print(agotados)

# 3. Generar una tupla con los productos cuyo stock sea menor a 5.
productos_bajos = tuple(item["producto"] for item in inventario if item["stock"] < 5)
print("\nProductos con stock < 5:")
print(productos_bajos)

# 4. Calcular el total de productos por categoría.
total_categoria = {}
for item in inventario:
    categoria = item["categoria"]
    if categoria not in total_categoria:
        total_categoria[categoria] = 0
    total_categoria[categoria] += item["stock"]

print("\nTotal de productos por categoría:")
print(total_categoria)