#entrada
total_dias = int(input("Digite a quantidade de dias: "))

#processamento
anos = total_dias // 365
meses = (total_dias % 365) // 30
dias = (total_dias % 365) % 30

#saida
print(f"{total_dias} dias equivalem a {anos} ano(s), {meses} mes(es) e {dias} dia(s).")