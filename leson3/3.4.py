#Замінити всі від’ємні на їх модуль.

import random
k=0
b = [random.randint(-50, 50) for i in range(15)]
s=sum(b) / len(b)
print(b)
x=[abs(x) for x in b]
print(x)
