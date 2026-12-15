
VALOR_HORA = 8
receita = 0

for i in range(1, 4):

    horas = int(input(f"Digite as horas de permanência do veículo {i}: "))

    while horas <= 0:
        print("Tempo inválido! Digite um número inteiro positivo.")
        horas = int(input(f"Digite novamente as horas do veículo {i}: "))

    cobranca = horas * VALOR_HORA

    receita += cobranca

    print(f"Valor a pagar pelo veículo {i}: R$ {cobranca:.2f}")

print("\n===== RELATÓRIO DO ESTACIONAMENTO =====")
print(f"Quantidade de veículos: 3")
print(f"Receita total: R$ {receita:.2f}")
