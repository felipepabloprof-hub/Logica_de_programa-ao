linhas = "="*50
cabecalho = linhas + "\nCONTROLE DE ESTOQUE\n"+linhas
produto = "\nComputador i8 18Gb Ram, SSD 500Gb\n"
valor= 1850.90
quantidade = 3

exibir = cabecalho + produto
valortotal = valor * quantidade

print(exibir)
print(f"valor: {valor:.2f}")
print(f"quantidade: {quantidade}")
print(f"valor total: {valortotal:.2f}")