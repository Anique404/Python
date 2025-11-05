# Global variable
a=10        # Global variable
def value():
    global a
    print(a)
    a=9      # local variable
    print(a)

value()
print(a)

# Enumerate

list=[2,3,9.6,"False"]
"""
index=0
for i in list:
    print(i,[index])
    index+=1
    """
# Both give the same result
for index,i in enumerate(list):
    print(i,[index])

# list comprehension

a=[2,5,10,7,16]
"""
b=[]
for i in a:
    if i%2==0 :
     b.append(i)
     print(b)
"""
b=[i for i in a if i%2==0]
print(b)

# in set

m=[1,3,5,7,5,1,8]
s={ i for i in m}
print(s)