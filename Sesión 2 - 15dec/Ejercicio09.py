while True:
    try:
        num = int(input("Introduce tu edad: "))
        print(f"Tienes {num} años.")
        break
    except ValueError:
        print("Introduce un número entero.")
