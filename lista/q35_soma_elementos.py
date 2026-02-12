#entrada
numero = int(input("Digite um número: "))

#processamento
milhar = numero // 1000
centena = (numero % 1000) // 100
dezena = (numero % 100) // 10
unidade = numero % 10
soma = milhar + centena + dezena + unidade

#saída
print(f"A soma dos dígitos do número {numero} é {soma}.")