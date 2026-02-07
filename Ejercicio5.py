# Datos de ejemplo
partidas = [
    ("Alex", "Bosque", 120),
    ("Luis", "Desierto", 90),
    ("Alex", "Bosque", 150),
    ("Ana", "Ciudad", 200),
    ("Luis", "Bosque", 110)
]

# 1. Calcular el total de puntos por jugador
puntos_por_jugador = {}
for jugador, _, puntos in partidas:
    if jugador in puntos_por_jugador:
        puntos_por_jugador[jugador] += puntos
    else:
        puntos_por_jugador[jugador] = puntos
print("Total de puntos por jugador:", puntos_por_jugador)

# 2. Obtener un conjunto con los mapas jugados
mapas_jugados = set(mapa for _, mapa, _ in partidas)
print("Mapas jugados:", mapas_jugados)

