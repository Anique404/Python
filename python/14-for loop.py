list = ["length","width"]

for name in list:
    if name.startswith('l'):
       print("hello"+name)

# Range function
for i in range(8):  # print 0 to 7
    print(i)

for i in range(4,8): # print 4 to 7
    print(i)

for i in range(1,8,2): # escape 2nd character
    print(i)
else :   # else is optional
    print("done")
