#entrada
anos_fumando = int(input("Digite o número de anos que você fuma: "))
cigarros_por_dia = int(input("Digite o número de cigarros que você fuma por dia: "))
preco_carteira = float(input("Digite o preço de uma carteira de cigarros: "))

#processamento
total_cigarros = anos_fumando * 365 * cigarros_por_dia
total_carteiras = total_cigarros / 20
total_gasto = total_carteiras * preco_carteira

#saída
print(f"Você gastou aproximadamente R$ {total_gasto:.2f} em cigarros ao longo de {anos_fumando} anos.")