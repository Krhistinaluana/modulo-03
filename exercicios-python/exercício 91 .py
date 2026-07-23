#Crie um programa onde 4 jogadores joguem um dado e tenha resultados aleatórios. Guarde esses resultados em um dicionário. No final, coloque esse dicionário em ordem, sabendo que o vencedor tirou o maior número no dado.

import random


jogadores = {}
for c in range(1,5):
    nome_jogador = f"jogador{c}"
    numero = random.randint(1,6)

    jogadores[nome_jogador] = numero
   

print(lista['jogador'])
print(lista['sorteio'])
