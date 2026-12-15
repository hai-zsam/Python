nota = input("Ingrese la nota: ")
if float(nota) < 5:
    print("La nota es insuficiente.")
elif float(nota) >= 5 and float(nota) <= 6.9:
    print("La nota es aprobado.")
elif float(nota) >= 7 and float(nota) <= 8.9:
    print("La nota es notable.")
else:
    print("La nota es sobresaliente.")