vl = float(input("Digite um valor: "))
qtd = int(input("Digite a quantidade: "))
divisão = vl / qtd
print(f"A divisão entre {vl} e {qtd:.2f} é: ")
print(f"Resultado com 2f : {divisão:.2f}")
print(f"Resultado com round: {round(divisão,2)}")