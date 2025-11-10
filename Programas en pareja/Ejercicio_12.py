entrada = input("Escribe números separados por comas: ")

numeros = entrada.split(",")
for i in range(len(numeros)):
    numeros[i] = float(numeros[i])

suma = sum(numeros)
media = suma / len(numeros)

suma_diferencias = 0
for n in numeros:
    suma_diferencias += (n - media) ** 2
desviacion = (suma_diferencias / len(numeros)) ** 0.5

print("La media es:", media)
print("La desviación típica es:", desviacion)
