# reduce function
from functools import reduce

fun=lambda a,b: a+b

l=[1,2,3,4]
val=reduce(fun,l)
print(val)

# filter function

def greater(num):
    if num>5:
        return True
    else:
        return False

l=[2,6,9,4]
print(list(filter(greater,l)))

# map function

def square(num):
    return num*num
l=[2,4,6]
print(list(map(square,l)))