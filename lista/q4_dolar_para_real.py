#entrada
cotacao_dolar = float(input("Digite a cotação do dólar: "))
valor_em_dolar = float(input("Digite o valor em dólares: "))

#processamento
valor_em_reais = valor_em_dolar * cotacao_dolar

#saída
print(f"O valor de {valor_em_dolar} dólares em reais é: R$ {valor_em_reais:.2f}.")