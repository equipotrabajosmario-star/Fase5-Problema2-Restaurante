# Fundamentos de Programacion - Fase 5
# Problema 2: Promociones de un restaurante
# Estudiante: ____________________

CATEGORIA_OBJETIVO = 'Platos fuertes'
UMBRAL = 25000
DESCUENTO = 0.15


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base * (1 - DESCUENTO)
    else:
        return precio_base


menu = [
    ['Bandeja paisa', 'Platos fuertes', 35000],
    ['Pechuga a la plancha', 'Platos fuertes', 30000],
    ['Pasta boloñesa', 'Platos fuertes', 25000],
    ['Ensalada César', 'Entradas', 18000],
    ['Jugo natural', 'Bebidas', 8000],
    ['Brownie con helado', 'Postres', 12000]
]

print('INFORME DE PROMOCIONES DEL RESTAURANTE')
print('-' * 55)
print(f"{'Producto':<25}{'Precio base':>15}{'Precio final':>15}")
for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(categoria, precio_base)
    print(f'{nombre:<25}{precio_base:>15,.0f}{precio_final:>15,.0f}')
print('-' * 55)
