compras = []

for i in range(3):
    item = input(f"Digite o {i + 1}º item da compra: ").strip()
    compras.append(item)

print("\n--- Lista de Compras ---")
for item in compras:
    print(item)

remover = input("\nDigite o item que deseja remover: ").strip()

if remover in compras:

    compras.remove(remover)
    print(f"\nItem '{remover}' removido com sucesso!")

else:
    print("\nItem não encontrado na lista.")

print("\n--- Lista Atualizada ---")
for item in compras:
    print(item)