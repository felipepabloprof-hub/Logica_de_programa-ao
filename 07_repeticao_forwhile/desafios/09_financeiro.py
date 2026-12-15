
saldo = 1000.0
total_depositos = 0.0
total_pagamentos = 0.0

while True:
    print("\n===== MENU FINANCEIRO =====")
    print("1 - Registrar depósito")
    print("2 - Registrar pagamento")
    print("3 - Consultar saldo")
    print("0 - Encerrar")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = float(input("Digite o valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            total_depositos += valor
            print("Depósito realizado com sucesso!")
        else:
            print("Erro: o valor deve ser maior que zero.")

    elif opcao == "2":
        valor = float(input("Digite o valor do pagamento: R$ "))

        if valor <= 0:
            print("Erro: o valor deve ser maior que zero.")
        elif valor > saldo:
            print("Erro: saldo insuficiente.")
        else:
            saldo -= valor
            total_pagamentos += valor
            print("Pagamento realizado com sucesso!")

    elif opcao == "3":
        print(f"Saldo atual: R$ {saldo:.2f}")

    elif opcao == "0":
        print("\n===== RELATÓRIO FINANCEIRO =====")
        print(f"Saldo inicial: R$ 1000.00")
        print(f"Total de depósitos: R$ {total_depositos:.2f}")
        print(f"Total de pagamentos: R$ {total_pagamentos:.2f}")
        print(f"Saldo final: R$ {saldo:.2f}")
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida! Tente novamente.")
