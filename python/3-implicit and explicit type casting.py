# implicit type casting
a=5
print("the type of a=",type(a))
b=10.8
print("the type of a=",type(b))
c=a+b
print("the type of a=",type(c))
# explicit type casting
a=5
b=float(a)   # convert int to float data type
print(b)
a=23.6
b=int(a)   # convert foat to int data type
print(b)
a=23.6
c=10
d=a<b
b=int(d)   # convert bool to int data type
print(b)