#entrada
numero = int(input("Digite um número inteiro (3 dígitos): "))

#processamento
centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10
inverso = unidade * 100 + dezena * 10 + centena

#saída
print(f"O número inverso de {numero} é {inverso}.")