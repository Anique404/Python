"""
s=int(input("enter a number="))
f=0
for i in range(1,s+1):
    if(s%i==0):
        f=f+1

if(f==2):
        print("prime number=",s)
else :
        print(" not a prime number=", s)
        """
# in funtion

def prime(s):
    f=0
    for i in range(1, s + 1):
        if (s % i == 0):
            f = f + 1

    if (f == 2):
        print("prime number=", s)
    else:
        print(" not a prime number=", s)

m=int(input("enter a number="))
prime(m)