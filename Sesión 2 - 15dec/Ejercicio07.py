def esPar(num):
    if num % 2 == 0:
        return True
    else:
        return False

for i in range(1, 6):
    if esPar(i):
        print(f"{i} es par")
    else:
        print(f"{i} es impar")