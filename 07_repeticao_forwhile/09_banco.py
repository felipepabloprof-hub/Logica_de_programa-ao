saldo = 500.0
while True:
    print("1 - Depositar | 2 - Sacar | 3 - Consultar | 0 - Sair")
    opcao = input("Opção: ")
    if opcao == "0":
        break
    elif opcao == "3":
        print(f"Saldo: R$ {saldo:.2f}")
    elif opcao in ("1", "2"):
        valor = float(input("Valor: "))
        if valor <= 0:
            print("Valor inválido")
        elif opcao == "1":
            saldo += valor
        elif valor <= saldo:
            saldo -= valor
        else:
            print("Saldo insuficiente")
    else:
        print("Opção inválida")
print(f"Saldo final: R$ {saldo:.2f}")
