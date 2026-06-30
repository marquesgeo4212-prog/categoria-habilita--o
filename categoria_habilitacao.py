rodas = int(input("Quantidade de rodas: "))
peso = float(input("Peso bruto (kg): "))
pessoas = int(input("Quantidade de pessoas: "))

if rodas == 2 or rodas == 3:
    print("Categoria A")

elif rodas >= 4 and pessoas > 8:
    print("Categoria D")

elif rodas >= 4 and peso > 6000:
    print("Categoria E")

elif rodas >= 4 and peso > 3500 and peso <= 6000:
    print("Categoria C")

elif rodas == 4 and pessoas <= 8 and peso <= 3500:
    print("Categoria B")

else:
    print("Categoria não identificada")