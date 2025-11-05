#create function
def show():
    print("My name is Anique")
def display():
    show()              # we can also display function in 2nd function
    print("My fathe name is Azhar")


show()
display()

# pass to arguments
def output(n):
    print("the value is=",n)
def put(w):
    print("the name is=",w)
x=10
output(x)
h="Anique"
put(h)

# add and subt

def add(x,y):
    result=x+y
    print("the sum of vaue is=",result)

add(10,30)

# return values

def sub(x,y):
    result=x-y
    return result

a=sub(10,30)
print("the sub of values is=",a)