listaCompra = ["pan", "leche", "huevos"]
listaCompra.append("fruta")
listaCompra.remove("leche")
for item in listaCompra:
    print("[" + item + "]")
print(len(listaCompra))