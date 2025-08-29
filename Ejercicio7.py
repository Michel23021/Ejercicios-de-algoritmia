# Comprobar si un número está fuera del rango -100 a 100
# -------------------------------------------------------------------
# Descripción:
#   Verifica si un número está dentro o fuera del rango [-100, 100].
#
# Entrada:
#   - numero (int)
#
# Proceso:
#   - Si numero > 100 o numero < -100 => fuera del rango
#
# Salida:
#   - Mensaje indicando la condición

numero = int(input("Ingrese un número: "))

if numero > 100 or numero < -100:
    print(f"✅ El número {numero} está fuera del rango (-100 a 100)")
else:
    print(f"❌ El número {numero} está dentro del rango (-100 a 100)")
