#entrada
ponto_1x = int(input("Digite a coordenada x do primeiro ponto: "))
ponto_1y = int(input("Digite a coordenada y do primeiro ponto: "))
ponto_2x = int(input("Digite a coordenada x do segundo ponto: "))
ponto_2y = int(input("Digite a coordenada y do segundo ponto: "))

#processamento
distancia = ((ponto_2x - ponto_1x) ** 2 + (ponto_2y - ponto_1y) ** 2) ** 0.5

#saída
print(f"A distância entre os pontos ({ponto_1x}, {ponto_1y}) e ({ponto_2x}, {ponto_2y}) é {distancia:.2f}.")