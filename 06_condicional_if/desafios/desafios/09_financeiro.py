saldo = float(input("Saldo: "))
conta = float(input("Conta: "))

if saldo < 0 or conta <= 0:
    print("Valores inválidos.")

else:
    if saldo >= conta:
        saldo = saldo - conta
        print("Pagamento autorizado.")

    else:
        print("Pagamento rejeitado. Saldo insuficiente.")

    print(f"Saldo atual: R$ {saldo:.2f}")