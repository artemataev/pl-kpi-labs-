k=int(input())
n=int(input())
f=0
while n!=0:
    x=n%10
    if x>k:
        f+=1
    n=n//10
print(f)