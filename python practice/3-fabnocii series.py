s=int(input("enter a number="))
n=0
m=1
i=1
while(i<=s):
    result=n+m
    print(result)
    n=m
    m=result
    i=i+1

# in function

def fab(n):
    x=0
    y=1
    for i in range(1,n+1):
        result=x+y
        x=y
        y=result
    return result


m=int(input("enter a number="))
output=fab(m)
print(output)