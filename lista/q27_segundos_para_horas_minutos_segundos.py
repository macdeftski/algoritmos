#entrada
total_segundos = int(input("Digite o total de segundos: "))

#processamento
horas = total_segundos // 3600
minutos = (total_segundos % 3600) // 60
segundos = total_segundos % 60

#saída
print(f"{total_segundos} segundos equivalem a {horas} hora(s), {minutos} minuto(s) e {segundos} segundo(s).")