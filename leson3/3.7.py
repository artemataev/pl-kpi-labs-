#Вивести список у зворотному порядку.

import random
k=0
b = [random.randint(-50, 50) for i in range(15)]
print(b)
x=b[::-1]
print(x)
