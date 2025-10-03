#⣿⠿⠿⠛⠛⠛⠟⠿⠻⣿⣿⡿⠿⠿⠛⠛⠛⠛⠿⢿
#⣷⣴⣾⠿⠿⠿⣷⢶⢾⣿⣿⡿⢶⡶⠿⠻⠛⣿⣶⣽
#⣿⣿⣏⠶⠀⠀⠭⢺⣺⣿⣿⣧⣺⠧⠄⠀⡰⢛⣽⣿
#⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
#⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿
#⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⢏⣾⣿
#⣿⣿⣿⣿⣿⠻⠿⠿⠿⠿⠿⠿⢛⣛⣭⣾⣿⣸⣿⣿
#⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧⣿⣿⣿

print("CALCULADORA DE RENDIMENTO - TACHI")

preco_combustivel = float(input("Digite o preço do combustivel (R$/L): "))
odometro_inicio = float(input("Digite a marcação do odometro no início do dia (Km): "))
odometro_final = float(input("Digite a marcação do odometro no final do dia (Km): "))
litros_gastos = float(input("Digite o número de litros de combustivel gato: "))
valor_recebido = float(input("Digite o valor total recebido dos passageiros (R$): "))

quilometragem_percorrida = odometro_final - odometro_inicio
media_consumo = quilometragem_percorrida / litros_gastos
gasto_combustivel = litros_gastos * preco_combustivel
lucro_liquido = valor_recebido - gasto_combustivel

print("\n" + "="*50)
print("RELATORIO DO DIA:")
print("="*50)
print(f"Quilometragem corrida: {quilometragem_percorrida:.1f} Km")
print(f"Combustivel gastoo: {litros_gastos:.1f} L")
print(f"Preço do combustivel: R$ {preco_combustivel:.2f}/L")
print(f"Gasto com combustivel: R$ {gasto_combustivel:.2f}")
print(f"Valor recebido dos passageiros: R$ {valor_recebido:.2f}")
print("-" * 50)
print(f"MEDIA DE CONSUMO: {media_consumo:.2f} Km/L")
print(f"LUCRO LIQUIDO DO DIA: R$ {lucro_liquido:.2f}")