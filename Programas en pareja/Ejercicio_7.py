abecedario = ["abcdefghijklmnopqrstuvwxyz"]


contador = 1
for n in abecedario[0]:
    if contador % 3 == 0:
        pass
    else:
        print(f"{n}", end="")
    contador += 1
