asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
notas = []

contador = 0

while contador < 5:
    nota = int(input(f"Ingrese la nota de {asignaturas[contador]}: "))
    notas.append(nota)
    contador += 1

vueltas = 0
for n in notas:
    if n < 70:
        print(f"Reprobo {asignaturas[vueltas]}")
    vueltas += 1
