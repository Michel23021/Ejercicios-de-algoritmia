# Ejercicio 9: Determinar permisos de administrador con código
# ------------------------------------------------------------
# Descripción:
#   El programa solicita un código y valida si corresponde
#   al del administrador.
#
# Entrada:
#   - codigo (str)
#
# Proceso:
#   - Comparar con el código correcto ("ADM123")
#
# Salida:
#   - Mensaje de acceso permitido o denegado

codigo = input("Ingrese el código de acceso: ")

if codigo == "ADM123":
    print("✅ Permisos de administrador concedidos")
else:
    print("❌ Acceso restringido")
