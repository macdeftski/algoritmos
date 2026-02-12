#entrada
numero = int(input("Digite um número inteiro (3 digitos): "))

#processamento
centena = numero // 100
dezena = (numero % 100) // 10
unidade = numero % 10
inverso = (unidade * 100) + (dezena * 10) + centena
soma = numero + inverso

#saida
print(f"A soma entre o número {numero} e seu inverso {inverso} é {soma}.")