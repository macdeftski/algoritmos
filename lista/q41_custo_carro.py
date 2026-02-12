#entrada
custo_fabrica = float(input("Digite o custo de fábrica do carro: R$ "))

#processamento
percentagem_distribuidor = custo_fabrica * 28/100
impostos = custo_fabrica * 45/100
custo_consumidor = custo_fabrica + percentagem_distribuidor + impostos

#saída
print(f"O custo do carro para o consumidor é R$ {custo_consumidor:.2f}.")