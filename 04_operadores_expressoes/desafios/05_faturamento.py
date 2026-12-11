anterior = float(input("Faturamento anterior positivo: "))
atual = float(input("Faturamento atual: "))

diferenca = atual - anterior
variacao = diferenca / anterior

print(f"Diferença: {diferenca:.2f}")
print(f"Variação: {variacao:.2f}")