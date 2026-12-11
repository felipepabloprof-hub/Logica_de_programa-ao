frase = "Era uma vez uma rã ranzinza e o sapo perneta"
pesquisa = input("Digite uma pesquisa: ")
rest1 = frase.find(pesquisa)
rest2 = pesquisa in frase
print(f"Frase {frase}")
print(f"Encontrou ({pesquisa}) na frase?: {rest1}")
print(f"Encontrou ({pesquisa}) na frase?: {rest2}")