# nome = "Paula Lins"
nome = [
    "Paula Lins" # posição 0
    ,"João Paulo" # 1
    ,"Carlos Eduardo" # 2
    ]

idade = [46,20,55]
profissao = [
    "Nutricionista"
    ,"Analista de Dados"
    ,"Instrutor"
    ]
# print(f"{nome}\n{idade}\n{profissao}")
linha = "="*50
t = len(nome)
while True:
    posicao = int(input("Digite um número: "))
    print(linha)
    print(f"Tamanho da lista: {t}")
    print(linha)

    if posicao < t and posicao > -t:
        print(f"Nome: {nome[posicao]}")
        print(f"Idade: {idade[posicao]}")
        print(f"Profissão: {profissao[posicao]}")
        print(f"{linha}\n")
    else:
        print(f"A posição {posicao}, é inválida")