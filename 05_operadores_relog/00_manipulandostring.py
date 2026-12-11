string = "felipepabloprof@gmail.com"
contar = len(string) # contar caracteres
posicaoini = string[0]
posicaofin = string[-1]
partestring = string[0:3]
maiuscula = string.upper()
minuscula = string.lower
busca = input("Pesquisar na string por: ")
resultado = busca in string # se existe na string
print(f"A string: {string} possue {contar} letras")
print(f"A letra inicial: {posicaoini}")
print(f"A última letra: {posicaofin}")
print(f"As três primeiras letras: {partestring}")
print(f"A busca por {busca} é: {resultado}")