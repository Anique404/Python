print("This is normal function")
def sum(a):
    return a+5

a=1
print(sum(a))

# lambda function
print("This is lambda function")
func=lambda a:a+5
square=lambda a:a*a
a=2
print(func(a))
print(square(a))

# join method
print("this is join method")

list=["computer","laptop","macbook"]
a="***".join(list)
print(a)

# formate method
print("this is formate method")

name="Anique"
fathername="Azhar"
# a=f"This is {name}"
car="Lambergeni"
mycar="Mustang"
yourcar="BMw"

a="This is {} and his father name {}".format(name,fathername)
s="This is my car {} and this is your car {} and {} his".format(mycar,yourcar,car)
h="This is my car {2} and this is your car {0} and {1} his".format(mycar,yourcar,car)

print(a)
print(s)
print(h)
