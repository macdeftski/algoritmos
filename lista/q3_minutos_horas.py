#entrada
total_minutos = int(input("Digite o número de minutos: "))

#processamento
horas = total_minutos // 60
minutos_restantes = total_minutos % 60

#saída
print(f"{total_minutos} minutos equivalem a {horas} horas e {minutos_restantes} minutos.")