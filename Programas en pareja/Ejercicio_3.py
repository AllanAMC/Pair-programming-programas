asignaturas = ["Matemáticas", "Física", "Química", "Historia",
               "Lengua", "Ingles", "Arte", "Formacion humana"]
notas = []

contador = 0

while contador < len(asignaturas):
    nota = input(f"Cual es la calificacion de {asignaturas[contador]}?\n\n> ")
    notas.append(nota)
    contador += 1

contador = 0
for notaf in notas:
    print(f"En {asignaturas[contador]} has sacado: {notas[contador]}")
    contador += 1
