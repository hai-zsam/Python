notas = {"Ana": 8, "Luis": 4.5, "Marta": 6}
for nombre, nota in notas.items():
    if nota >= 5:
        print(f"{nombre}: Aprobado")
    else:
        print(f"{nombre}: Suspenso")