print("1. Sumar" + "\n2. Restar" + "\n3. Salir")
opcion = input("Seleccione una opción: ")
if opcion == "1":
    primerNum = int(input("Ingrese el primer número: "))
    segundoNum = int(input("Ingrese el segundo número: "))
    print("Suma: " + str(primerNum + segundoNum))
elif opcion == "2":
    primerNum = int(input("Ingrese el primer número: "))
    segundoNum = int(input("Ingrese el segundo número: "))
    print("Resta: " + str(primerNum - segundoNum))
elif opcion == "3":
    print("Saliendo del programa...")