notas = [7, 5.5, 9 , 6.5]
notaMasAlta = 0
mediaNota = 0
for i in range(len(notas)):
    if notas[i] > notaMasAlta:
        notaMasAlta = notas[i]
    mediaNota += notas[i]
mediaNota /= len(notas)

print("La media de las notas es: " + str(mediaNota))
print("La nota más alta es: " + str(notaMasAlta))
