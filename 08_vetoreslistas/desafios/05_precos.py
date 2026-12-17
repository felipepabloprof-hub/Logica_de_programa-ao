precos = []

for i in range(4):
    while True:
        preco = float(input(f"Digite o preço do estabelecimento {i + 1}: R$ "))

        if preco > 0:
            precos.append(preco)
            break
        else:
            print("Preço inválido! Digite um valor positivo.")

menor = min(precos)
maior = max(precos)

total = sum(precos)
media = total / len(precos)

print("\n--- Relatório de preços ---")
print(f"Preços em ordem crescente: {sorted(precos)}")
print(f"Menor preço: R$ {menor:.2f}")
print(f"Maior preço: R$ {maior:.2f}")
print(f"Preço total: R$ {total:.2f}")
print(f"Preço médio: R$ {media:.2f}")