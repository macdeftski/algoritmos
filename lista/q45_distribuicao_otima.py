#entrada
valor = float(input("Digite o valor do saque: R$ "))

#processamento
notas_50 = valor // 50
resto_50 = valor % 50
notas_10 = resto_50 // 10
resto_10 = resto_50 % 10
notas_5 = resto_10 // 5
resto_5 = resto_10 % 5
notas_1 = resto_5 // 1

#transformando as quantidades de notas em números inteiros
notas_50 = int(notas_50)
notas_10 = int(notas_10)
notas_5 = int(notas_5)
notas_1 = int(notas_1)

#saída
print(f"Você sacou: {notas_50} notas de 50, {notas_10} notas de 10, {notas_5} notas de 5 e {notas_1} notas de 1.")