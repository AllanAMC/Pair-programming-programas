vocales = "aeiou"


palabra = input("Ingrese la palabra: ")
contador = 0
for letra in palabra:
    if letra in vocales:
        contador += 1

print(f"La palabra {palabra}, tiene {contador}")
