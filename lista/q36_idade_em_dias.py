#entrada
total_anos = int(input("Digite a sua idade em anos: "))
total_meses = int(input("Digite a sua idade em meses: "))
total_dias = int(input("Digite a sua idade em dias: "))

#processamento
idade_em_dias = (total_anos * 365) + (total_meses * 30) + total_dias

#saída
print(f"Sua idade em dias é {idade_em_dias} dias.")