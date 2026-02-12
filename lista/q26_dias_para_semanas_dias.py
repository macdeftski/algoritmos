#entrada
total_dias = int(input("Digite a quantidade  de dias: "))

#processamento
semanas = total_dias // 7
dias = total_dias % 7

#saída
print(f"{total_dias} dias equivale(m) a {semanas} semana(s) e {dias} dia(s).")