#Створити список, у якому всі елементи подвоєні.

import random
k=0
b = [random.randint(-50, 50) for i in range(15)]
print(b)
x=[i*2 for i in b]
print(x)
