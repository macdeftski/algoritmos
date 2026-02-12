#entrada
valor_mercadoria = float(input("Digite o valor da mercadoria: R$ "))

#processamento
prestacao = valor_mercadoria // 3
entrada = valor_mercadoria - (prestacao * 2)

#saída
print(f"O valor da entrada é R$ {entrada:.2f} e o valor de cada uma das duas prestações é R$ {prestacao:.2f}.")