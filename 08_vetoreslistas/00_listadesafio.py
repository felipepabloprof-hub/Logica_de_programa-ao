estoque = [
        [1, "Mouse", 45.90, 20]
        ,[2, "Teclado", 89.90, 15]
        ,[3, "Monitor", 749.00, 8]
        ,[4, "Headset", 129.50, 12]
        ]
while True:
    print("\n===ESTOQUE===")
    print("1 - Mostrar produtos")
    print("2 - Adicionar produtos")
    print("3 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        total = 0

        for codigo, nome, preco, quantidade in estoque:
            print(f"{codigo} / {nome} / R$ {preco} / Quantidade: {quantidade}")
            total = total + preco * quantidade

            print(f"\nValor total em estoque: R$ {total:.2f}")

    elif opcao == "2":
        nome = input("Nome:")
        preco = float(input("Preço: ").replace(".",","))