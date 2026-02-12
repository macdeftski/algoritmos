#entrada
total_horas = int(input("Digite o total de horas: "))

#processamento
semanas = total_horas // (7 * 24)
dias = (total_horas % (7 * 24)) // 24
horas = total_horas % 24

#saída
print(f"{total_horas} horas equivalem a {semanas} semana(s), {dias} dia(s) e {horas} hora(s).")