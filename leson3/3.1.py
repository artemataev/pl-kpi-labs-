#Є список із 15 чисел. Знайти їх середнє значення.

import random
b=0
for i in range(15):
    a = random.randint(-50,50)
    b=b+a
    print(a,end=' ')
print(b/15)