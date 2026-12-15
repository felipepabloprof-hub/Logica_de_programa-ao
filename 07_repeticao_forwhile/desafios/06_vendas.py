
faturamento = 0
vendas = 0

while True:

    valor = float(input("Digite o valor da venda (0 para encerrar): R$ "))

    if valor == 0:
        break

    if valor < 0:
        print("Valor inválido! Venda ignorada.")
        continue

    faturamento += valor

    vendas += 1

print("\n===== RELATÓRIO DE VENDAS =====")
print(f"Quantidade de vendas válidas: {vendas}")
print(f"Faturamento total: R$ {faturamento:.2f}")
