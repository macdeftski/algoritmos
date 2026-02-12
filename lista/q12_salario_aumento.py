#entrada
salario = float(input("Digite o salário do trabalhador: "))

#processamento
aumento = salario * 25/100
novo_salario = salario + aumento

#saída
print(f"O novo salário do trabalhador após o aumento de 25% é: R$ {novo_salario:.2f}.")