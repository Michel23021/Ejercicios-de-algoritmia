#  Validar si la cadena ingresada es "admin"
# ------------------------------------------------------
# Descripción:
#   El programa concede acceso si el usuario ingresado es "admin".
#
# Entrada:
#   - usuario (str)
#
# Proceso:
#   - Comparar la cadena con "admin"
#
# Salida:
#   - Mensaje de acceso concedido o denegado

usuario = input("Ingrese el nombre de usuario: ")

if usuario.lower() == "admin":
    print("✅ Acceso concedido")
else:
    print("❌ Acceso denegado")
