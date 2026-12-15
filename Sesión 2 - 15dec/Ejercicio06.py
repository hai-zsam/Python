def saludar(nombre, saludo="Hola"):
    return(f"{saludo}, {nombre}!")

nombre = input("Introduce tu nombre: ")
print(saludar(nombre))