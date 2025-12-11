import random
import time
from datetime import datetime

print("Sistema iniciando...")
time.sleep(3)

numero = random.randint(1 , 24)
agora = datetime.now()

print("Numero gerado: ", numero)
print("Horario: ", agora)
print("Sistema finalizado!")







print("\n")









import random
import time
from datetime import datetime

print("Sistema iniciando...")
time.sleep(3)
n = int(input("Digite um numero para começo: "))
nn = int(input("Digite um numero para terminar: "))

numero = random.randint(n , nn)
agora = datetime.now()

print("Numero gerado: ", numero)
print("Horario: ", agora)
print("Sistema finalizado!")