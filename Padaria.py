pao = float(input("Digite a quantidade de pão:"))
broa = float(input("Digite a quantidade de broas:"))
vpao = pao * 0.80
vbroa = broa * 2.50
arrecadado = vpao + vbroa
fab = arrecadado * 43/100
lucro = arrecadado - fab
poup = lucro * 15/100
euro = lucro * (0.15) / 6.14
print(f"A venda total de pão è: R${vpao: .2f}")
print(f"A venda total de broa è: R${vbroa: .2f}")
print(f"O custo da fabricação é: R${fab: .2f}")
print(f"O valor a ser guardado na poupança é: R${poup: .2f}")
print(f"O valor de Euro comprado é : R${euro: .2f}")