nomes = [
    "Maria"
    ,"Paulo"
    ,"José"
    ]
idade = [
        45,
        28,
        18
]
nm = input("Digite novo nome: ")
id = int(input("Digite a idade: "))
nomes.append(nm)
idade.append(id)
for i in range(len(nomes)):
    ordem = i+1
    print(f"{ordem} Nome: {nomes[i]} / idade: {idade[i]}")