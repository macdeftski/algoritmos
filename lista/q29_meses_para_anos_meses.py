#entrada
meses = int(input("Digite a quantidade de meses: "))

#processamento
anos = meses // 12
meses_restantes = meses % 12

#saida
print(f"{meses} meses correspondem a {anos} ano(s) e {meses_restantes} mês(es).")
