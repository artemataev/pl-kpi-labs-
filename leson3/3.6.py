# Знайти суму елементів із непарними індексами.

import random
k=0
b = [random.randint(-50, 50) for i in range(15)]
s=sum(b) / len(b)
print(b)
x= sum(b[i] for i in range(1,len(b),2))
print(x)
