temperatura = float(input("Temperatura: "))

if temperatura <20:
    print(f"{temperatura} é frio")
elif temperatura <30:
    print(f"{temperatura} é agradavel")
else:
    temperatura >30
    print(f"{temperatura} é quente")
