produtos = ["Computador","Teclado"]
preco = [2500,85]
estoque = [10,10]

prod = input("Digite o nome do produto:")
prc = float(input("Digite o preço do produto:"))
estq = int(input("Digite o estoque do produto:"))

produtos.append(prod)
preco.append(prc)
estoque.append(estq)

linha = "="*50
for i in range(len(produtos)):
    n = i+1
    print(linha)
    print(f"{n}.{produtos[i]} - Preço: {preco[i]} / Estoque: {estoque[i]}")
    print(linha)
    total = preco[i]*estoque[i]
    print(linha)
    print(f"Total estoque: R${total}")