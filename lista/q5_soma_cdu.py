#entrada
numero = int(input("Digite um número: "))

#processamento
centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10
soma = centena + dezena + unidade

#saída
print(f"A soma dos dígitos do número {numero} é: {soma}.")