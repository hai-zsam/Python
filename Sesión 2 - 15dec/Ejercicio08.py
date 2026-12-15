def tirarDado():
    import random
    return random.randint(1, 6)

primerDado = tirarDado()
segundoDado = tirarDado()
suma = primerDado + segundoDado

print(f"Primer dado: {primerDado}\nSegundo dado: {segundoDado}\nSuma: {suma}")