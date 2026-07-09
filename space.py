import math
import random
distancia_base = random.randint(100, 1000)
distancia_real = math.sqrt(distancia_base**2)
combustivel = float(input("Digite a quantidade de combustível disponível na nave: "))
autonomia = combustivel * 15
print("-" * 40)
print(f"Distância até o planeta: {distancia_real:.2f} km")
print(f"Autonomia atual da nave: {autonomia:.2f} km")
print("-" * 40)
if autonomia >= distancia_real:
    print("🚀 SUCESSO: Combustível suficiente! A nave alcançará o planeta.")
else:
    print("🚨 FALHA: Combustível insuficiente! A nave não conseguirá chegar ao destino.")