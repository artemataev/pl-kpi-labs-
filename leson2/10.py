n=int(input())
t=0
while n!=0:
    x=n%10
    if x>t:
        t=x
    n=n//10
print(t)