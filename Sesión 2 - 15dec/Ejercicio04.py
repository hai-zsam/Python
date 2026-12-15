diccionario = {'nombre': 'Sara', 'edad': 21, 'ciudad': 'Valencia'}
for clave, valor in diccionario.items():
    print(f"{clave}: {valor}")
print("================================")
diccionario['edad'] = 22
diccionario['telefono'] = '123456789'
for clave, valor in diccionario.items():
    print(f"{clave}: {valor}")