"""
Fase 5 - Evaluacion Final POA
Curso: Fundamentos de Programacion 
Problema 2: Menu de un restaurante con promocion

Descripcion:
Se tiene una matriz con el formato [Nombre del producto, Categoria, Precio base].
Se aplica un 15 % de descuento a los productos que:
  1) pertenezcan a la categoria objetivo,
  2) tengan un precio base mayor al umbral establecido.
En cualquier otro caso se mantiene el precio base.
"""

# ---------------------------------------------------------------
# 1. CONSTANTES (parametros de la promocion)
# ---------------------------------------------------------------
CATEGORIA_OBJETIVO = "Platos fuertes"   # categoria que entra en promocion
UMBRAL_PRECIO = 20000                   # el precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15             # 15 %

# ---------------------------------------------------------------
# 2. MATRIZ DE DATOS: [Nombre del producto, Categoria, Precio base]
# --------------------------------------------------------------- 
menu = [
    ["Bandeja paisa",   "Platos fuertes", 32000],
    ["Sancocho",        "Platos fuertes", 28000],
    ["Arroz con pollo", "Platos fuertes", 18000],  # categoria objetivo, pero precio bajo
    ["Empanadas",       "Entradas",        9000],
    ["Limonada",        "Bebidas",         7000],
    ["Cheesecake",      "Postres",        22000],  # precio alto, pero otra categoria
    ["Tres leches",     "Postres",        12000],
]


# ---------------------------------------------------------------
# 3. FUNCION: calcula el precio final de un producto
# ---------------------------------------------------------------
def calcular_precio_final(
    categoria,
    precio_base,
    categoria_objetivo=CATEGORIA_OBJETIVO,
    umbral_precio=UMBRAL_PRECIO,
    porcentaje_descuento=PORCENTAJE_DESCUENTO,
):
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        return precio_base * (1 - porcentaje_descuento)
    return precio_base


# ---------------------------------------------------------------
# 4. PROGRAMA PRINCIPAL: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
def main():
    print("=" * 62)
    print("MENU CON PROMOCION")
    print(f"Categoria objetivo: {CATEGORIA_OBJETIVO} | "
          f"Umbral: ${UMBRAL_PRECIO:,.0f} | "
          f"Descuento: {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print("=" * 62)
    print(f"{'Producto':<18}{'Precio base':>14}{'Precio final':>16}")
    print("-" * 62)

    for nombre, categoria, precio_base in menu:

        precio_final = calcular_precio_final(categoria, precio_base)

        # Marca visual si tuvo promocion
        marca = " <- promocion" if precio_final < precio_base else ""
        print(f"{nombre:<18}${precio_base:>12,.0f}${precio_final:>14,.0f}{marca}")

    print("=" * 62)


main()
