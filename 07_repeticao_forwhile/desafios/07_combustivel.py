
total_km = 0
total_litros = 0

for i in range(1, 4):

    distancia = float(input(f"Digite a distância da viagem {i} (km): "))
    litros = float(input(f"Digite os litros consumidos na viagem {i}: "))

    while distancia <= 0 or litros <= 0:
        print("Valores inválidos! Digite valores positivos.")

        distancia = float(input(f"Digite novamente a distância da viagem {i} (km): "))
        litros = float(input(f"Digite novamente os litros da viagem {i}: "))

    total_km += distancia
    total_litros += litros

consumo = total_km / total_litros

print("\n== RELATÓRIO DE COMBUSTÍVEL ==")
print(f"Distância total: {total_km:.2f} km")
print(f"Total de litros consumidos: {total_litros:.2f} L")
print(f"Consumo global: {consumo:.2f} km/L")