a=int(input())
k=0
t=0
while a!=0:
    x=a%10
    k+=x
    a=a//10
    t+=1
print(k//t)