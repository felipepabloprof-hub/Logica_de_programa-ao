vendidos = int(input("Quantidade vendida positiva: "))
devolvidos = int(input("Quantidade devolvida: "))
preco = float(input("Preço unitário: "))

liquidos = vendidos - devolvidos
faturamento_bruto = vendidos * preco
valor_devolucoes = devolvidos * preco
faturamento_liquido = faturamento_bruto + valor_devolucoes
percentual_devolucoes = devolvidos / vendidos * 100

print(f"Quantidade líquida vendida: {liquidos}")
print(f"Faturamento bruto: {faturamento_bruto}")
print(f"Valor das devoluções: {valor_devolucoes}")
print(f"Total de faturamento: {faturamento_liquido}")
print(f"Percentual das devoluções: {percentual_devolucoes}")
