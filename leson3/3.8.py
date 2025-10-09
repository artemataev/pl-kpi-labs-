#Обчислити суму кубів усіх чисел.

import random
k=0
b = [random.randint(-50, 50) for i in range(15)]
print(b)
x=sum(i**3 for i in b)
print(x)
