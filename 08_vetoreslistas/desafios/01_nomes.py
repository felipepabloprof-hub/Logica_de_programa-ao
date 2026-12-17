nomes = []

for i in range(5):
    nome = input(f"Digite o nome do {i + 1}º convidado: ").strip()

    while nome == "":
        print("Nome inválido! Digite novamente.")
        nome = input(f"Digite o nome do {i + 1}º convidado: ").strip()

    nomes.append(nome)

print("\n--- Lista de Convidados ---")

for i, nome in enumerate(nomes, start=1):
    print(f"{i}. {nome}")

print(f"\nTotal de convidados: {len(nomes)}")