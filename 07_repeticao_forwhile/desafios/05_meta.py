
meta = int(input("Meta: "))

producao = 0
lotes = 0

while meta <= 0:
    print("Meta inválida! Digite um valor positivo.")
    meta = int(input("Digite a meta novamente: "))

while producao < meta:

    quantidade = int(input("Digite a quantidade produzida no lote: "))

    if quantidade <= 0:
        print("Lote inválido! Não será contabilizado.")
        continue

    producao += quantidade

    lotes += 1

print("\n===== RELATÓRIO DE PRODUÇÃO =====")
print(f"Meta: {meta}")
print(f"Produção acumulada: {producao}")
print(f"Quantidade de lotes válidos: {lotes}")