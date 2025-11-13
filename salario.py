salariob = float(input("Digite salario bruto do funcionário:"))
ir = salariob * 11/100
inss = salariob * 8/100
sindicato = salariob * 5/100
descontos = ir + inss + sindicato
saliq = salariob - descontos

print("Salario Bruto: Valor R$ ",salariob)
print("Imposto de renda 11%: Valor R$", ir)
print("INSS 8%: Valor R$", inss)
print("Sindicato 5%: Valor R$", sindicato)
print("Total de descontos: Valor R$", descontos)
print("Salario Liquido: Valor R$", saliq)