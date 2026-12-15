passwordUsr = input("Ingrese una contraseña: ")
password = "123456"

while passwordUsr != password:
    print("Contraseña incorrecta. Intente nuevamente.")
    passwordUsr = input("Ingrese una contraseña: ")

print("Contraseña correcta. Acceso concedido.")