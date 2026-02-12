#entrada
latao_kg = float(input("Digite a quantidade desejada de latão em kg: "))

#processamento
cobre_kg = latao_kg * 70/100
zinco_kg = latao_kg * 30/100

#saída
print(f"Para obter {latao_kg:.2f} kg de latão, é necessário utilizar {cobre_kg:.2f} kg de cobre e {zinco_kg:.2f} kg de zinco.")