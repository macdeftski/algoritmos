#entrada
nota_1 = float(input("Digite a primeira nota: "))
peso_1 = float(input("Digite o peso da primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))
peso_2 = float(input("Digite o peso da segunda nota: "))
nota_3 = float(input("Digite a terceira nota: "))
peso_3 = float(input("Digite o peso da terceira nota: "))

#processamento
soma = (nota_1 * peso_1) + (nota_2 * peso_2) + (nota_3 * peso_3)
soma_pesos = peso_1 + peso_2 + peso_3
media_ponderada = soma / soma_pesos

#saída
print(f"A média ponderada das notas é {media_ponderada:.1f}.")