numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


numeros_inversos = sorted(numeros, reverse=True)
for n in numeros_inversos:
    print(n, end="")
    if n != 1:
        print(",", end="")
