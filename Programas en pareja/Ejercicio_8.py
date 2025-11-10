def inversion(*Palabra):
    a = -1
    polindromo = ""
    for _ in Palabra[0]:
        for j in Palabra[0][a]:
            polindromo += j
            a -= 1
    return polindromo


def es_polindromo(letra):
    a = letra.lower().strip()
    a = a.replace(" ", "")
    b = inversion(a)

    if a == b:
        print("Es palindromo")
    else:
        print("No es palindromo")


frase = input("Ingrese la palabra: ")


es_polindromo(frase)
