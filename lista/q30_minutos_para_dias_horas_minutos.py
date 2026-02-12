#entrada
total_minutos = int(input("Digite o total de minutos: "))

#processamento
dias = total_minutos // 1440 
horas = (total_minutos % 1440) // 60
minutos = total_minutos % 60

#saida
print(f"{total_minutos} minutos equivalem a {dias} dia(s), {horas} hora(s) e {minutos} minuto(s).")