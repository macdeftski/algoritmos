#entrada
numerador_1 = int(input("Digite o numerador da primeira fração: "))
denominador_1 = int(input("Digite o denominador da primeira fração: "))
numerador_2 = int(input("Digite o numerador da segunda fração: "))
denominador_2 = int(input("Digite o denominador da segunda fração: "))

#processamento
soma_numeradores = numerador_1 * denominador_2 + numerador_2 * denominador_1
soma_denominadores = denominador_1 * denominador_2

#saída
print(f"A soma das frações {numerador_1}/{denominador_1} e {numerador_2}/{denominador_2} é {soma_numeradores}/{soma_denominadores}.")