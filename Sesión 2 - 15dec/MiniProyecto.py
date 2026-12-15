opcion = input("1. Añadir contacto\n2. Listar contactos\n3. Buscar contacto\n4. Salir")
contactos = {}

while True:
    try:
        opcion = int(input("Elige una opción: "))
        if opcion == 1:
            nombre = input("Introduce el nombre del contacto: ")
            telefono = input("Introduce el teléfono del contacto: ")
            contactos[nombre] = telefono
        elif opcion == 2:
            for nombre, telefono in contactos.items():
                print("Nombre: " + nombre + ", Teléfono: " + str(telefono))
        elif opcion == 3:
            nombre = input("Introduce el nombre del contacto a buscar: ")
            if nombre in contactos:
                print("Nombre: " + nombre + ", Teléfono: " + str(contactos[nombre]))
            else:
                print("Contacto no encontrado.")
        elif opcion == 4:
            print("Saliendo del programa...")
            break
    except ValueError:
        print("Introduce un número válido.")