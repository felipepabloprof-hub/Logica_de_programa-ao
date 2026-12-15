estoque = 50
PRECO = 20

faturamento = 0
unidades_vendidas = 0

while True: 
    print("\n="*50)
    print("SISTEMA DE GESTÃO DA DISTRIBUIDORA")
    print("="*50)
    print("1 - Registrar entrada")
    print("2 - Registrar venda")
    print("3 - Consultar relatório")
    print("0 - Encerrar")
    print("="*50)

    opcao = input("Escolha a opção: ")

    if opcao == "1":
        quantidade = int(input("Digite a quantidade de produtos recebidos: "))

        if quantidade > 0:
            estoque += quantidade
            print("Entrada registrada com sucesso!")
            print(f"Estoque atual: {estoque} unidades.")
        else:
            print("Erro: a quantidade deve ser maior que zero.")


        