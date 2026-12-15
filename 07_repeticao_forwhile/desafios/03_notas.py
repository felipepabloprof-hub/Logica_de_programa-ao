total = 0
aprovados = 0

for i in range(1, 6):

    nota = float(input(f"Digite a {i}ª nota: "))

    while nota < 0 or nota > 10:
        print("Nota inválida! Digite uma nota entre 0 e 10.")
        nota = float(input(f"Digite a {i}ª nota novamente: "))

    total += nota

    if nota >= 7:
        aprovados += 1

media = total / 5

print("\n--- RELATÓRIO DA TURMA ---")
print(f"Média da turma: {media:.2f}")
print(f"Quantidade de notas maiores ou iguais a 7: {aprovados}")