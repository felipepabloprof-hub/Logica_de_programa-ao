vendas = float(input("Vendas: "))

SALARIO_FIXO = 1600

if vendas < 0:
    print("Valor de vendas inválido.")

else:
    if vendas < 5000:
        taxa = 0.03
    elif vendas < 10000:
        taxa = 0.05
    else:
        taxa = 0.08

    comissao = vendas * taxa

    remuneracao = SALARIO_FIXO + comissao

    print(f"Total de vendas: R$ {vendas:.2f}")
    print(f"Taxa de comissão: {taxa * 100:.0f}%")
    print(f"Comissão: R$ {comissao:.2f}")
    print(f"Salário fixo: R$ {SALARIO_FIXO:.2f}")
    print(f"Remuneração total: R$ {remuneracao:.2f}")