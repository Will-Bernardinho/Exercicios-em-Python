import math

alt = float(input("Digite a altura da parede: "))
comp = float(input("Digite o comprimento da parede: "))
area = alt * comp
tinta = area /3
latas = math.ceil(tinta /3.6)
total = latas *107
print("A quantidade de latas é:", latas, "latas")
print(f"O preço total é: R${total:.2f}")