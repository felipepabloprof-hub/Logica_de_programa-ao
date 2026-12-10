valor = float(input("Digite um valor: "))
porcentagem = float(input("Digite um valor %: "))
calcular = valor * porcentagem / 100
print("="*40)
print("CÁLCULO PORCENTAGEM")
print("="*40)
print(f"Valor da compra: R$ {valor:.2f}")
print(f"Porcentagem: {porcentagem:.2f}%")
print(f"Valor da multa: R$ {calcular:.2f}")