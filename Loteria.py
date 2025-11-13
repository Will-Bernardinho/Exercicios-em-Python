
premio = float(input("Digite o valor do premio: "))
desc = premio * 7/100
premiodesc = premio - desc
gan1 = premiodesc * 46/100
gan2 = premiodesc * 32/100
gan3 = premiodesc * 22/100
print(f" O total do premio é: R${premio: .2f}")
print(f" O total do premio com desconto é: R${premiodesc: .2f}")
print(f" O total do imposto é: R${desc: .2f}")
print(f" O primeiro ganhador receberá: R${gan1: .2f}")
print(f" O segundo ganhador receberá: R${gan2: .2f}")
print(f" O terceiro ganhador receberá: R${gan3: .2f}")
