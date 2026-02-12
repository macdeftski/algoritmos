#entrada
total_metros = int(input("Digite o total de metros: "))

#processamento
quilometros = total_metros // 1000
metros = total_metros % 1000

#saída
print(f"{total_metros} metros equivalem a {quilometros} km e {metros} m.")
