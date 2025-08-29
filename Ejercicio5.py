#2023   Comprobar si un año es bisiesto
# --------------------------------------------
# Descripción:
#   El programa comprueba si un año es bisiesto
#   usando las reglas del calendario gregoriano.
#
# Entrada:
#   - anio (int): año ingresado por el usuario
#
# Proceso:
#   - Un año es bisiesto si:
#       * Es divisible entre 4 y no entre 100, o
#       * Es divisible entre 400
#
# Salida:
#   - Mensaje indicando si el año es bisiesto o no

def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

anio = int(input("Ingrese un año: "))

if es_bisiesto(anio):
    print(f"✅ El año {anio} es bisiesto")
else:
    print(f"❌ El año {anio} no es bisiesto")