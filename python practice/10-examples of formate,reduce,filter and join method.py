# formate method example
print("This is formate method example")

name="Anique Azhar"
marks=84
phoneno=1233344221

a=("My name is {} and my marks is {} and my phone no is {}")
m=a.format(name,marks,phoneno)
print(m)

# join method  example
print("This is join method example")

a=int(input("enter a number="))
mul= [str(i*a) for i in range(1,11)]
print(mul)

sep="\n".join(mul)
print(sep)

# filter method  example
print("This is filter method example")

fun=lambda n:n%5==0

l=[2,5,9,55,65,89,85]
print(list(filter(fun,l)))

# reduce method  example
print("This is reduce method example")

from functools import reduce

n=[2,5,9,65,1,54]
greatest=reduce(max,n)
print(greatest)

