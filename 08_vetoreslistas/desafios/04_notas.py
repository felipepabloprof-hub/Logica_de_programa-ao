notas = []

for i in range(5):
    while True:
        nota = float(input(f"Digite a nota {i + 1} (0 a 10): "))

        if 0 <= nota <= 10:
            notas.append(nota)
            break
        else:
            print("Nota inválida! Digite um valor entre 0 e 10.")

notas.sort(reverse=True)

aprovadas = 0

for nota in notas:
    if nota >= 7:
        aprovadas += 1

print("\n--- Resultado das notas ---")
print(f"Notas em ordem decrescente: {notas}")
print(f"Quantidade de notas maiores ou iguais a 7: {aprovadas}")

if aprovadas >= 3:
    print("Classificação: Bom desempenho!")
else:
    print("Classificação: Precisa melhorar.")