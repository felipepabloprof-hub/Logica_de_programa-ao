temperaturas = []

for i in range(7):
    temperatura = float(input(f"Digite a temperatura do dia {i + 1}: "))
    temperaturas.append(temperatura)

media = sum(temperaturas) / len(temperaturas)

maior = max(temperaturas)
menor = min(temperaturas)

acima_media = 0

for temperatura in temperaturas:
    if temperatura > media:
        acima_media += 1

print("\n--- Indicadores de temperatura ---")
print(f"Temperatura média: {media:.2f} °C")
print(f"Maior temperatura: {maior:.2f} °C")
print(f"Menor temperatura: {menor:.2f} °C")
print(f"Temperaturas acima da média: {acima_media}")
