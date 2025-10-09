#Порахувати кількість чисел, більших за середнє.

import random
k=0
b = [random.randint(-50, 50) for i in range(15)]
s=sum(b) / len(b)
for i in b:
    if i > s:
        k += 1
print(k)

    