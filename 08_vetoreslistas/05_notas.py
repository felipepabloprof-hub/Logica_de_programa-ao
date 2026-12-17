notas = []

for i in range(4):
    nota = float(input(f"Nota válida: "))

    while not 0 <= nota <= 10:

        nota = float(input("Nota válida: "))

    notas.append(nota)

print("Maior:", max(notas))   
print("Menor:", min(notas))