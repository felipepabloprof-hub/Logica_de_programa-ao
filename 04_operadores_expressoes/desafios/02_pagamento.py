DESCONTO_AVISTA = 10
TAXA_PARCELAMENTO = 6 

txdesc = 10 #desc pagamento à vista
txparc = 6 #taxa de 6% quando parcelado

valorcompra = float(input("Digite o valor da compra: "))
parcelas = int(input("Digite a quantidde de parcelas: "))
valordesconto = valorcompra * txdesc / 100
valordataxa = valorcompra + txparc / 100

valorcompradesc = valorcompra - valordesconto
valorcomprataxa = valorcompra + valordataxa

valordaparcela = valorcompra / parcelas
print(f"Valor da compra: {valorcompra:.2f}".replace(".",","))
print(f"Quantidade parcelas: {parcelas}")
print(f"DETALHAMENTO COM DESCONTO")
print("="*40)
print(f"Valor com desconto: R$ {valorcompradesc:.2f}".replace(".",","))
print("="*40)
print(f"SIMULADO COMPRA PARCELADA")
print(f"Valor com taxa: R$ {valorcomprataxa:.2f}".replace(".",","))
print(f"Valor da parcela: {parcelas}x de R$ {valordaparcela}".replace(".",","))
