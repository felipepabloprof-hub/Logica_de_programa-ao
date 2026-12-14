total = float(input("Total: "))
opcao = input("1 - Pix; 2 - Cartão: ")

if total < 0:
    print("Erro: o valor da compra não pode ser negativo.")

elif opcao == "1":
    desconto = total * 0.10

    total_pagar = total - desconto

    print(f"Valor original: R$ {total:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total a pagar: R$ {total_pagar:.2f}")

elif opcao == "2":
    desconto = 0
    total_pagar = total

    print(f"Valor original: R$ {total:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total a pagar: R$ {total_pagar:.2f}")

else:
    print("Opção inválida. Escolha 1 para Pix ou 2 para Cartão.")