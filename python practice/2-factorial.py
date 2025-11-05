"""
n=int(input("enter a number="))
i=1
f=1
while(i<=n):
    f=f*i
    i=i+1
print(f)
"""
# in functions

def fac(n):
    f=1
    for i in range(1,n+1):
        f=f*i
    return f

m=int(input("enter a number="))
result=fac(m)
print(result)
