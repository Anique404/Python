# triangle
for i in range(1,5):
     print("*"*i)

# 2nd triangle

s=int(input("enter a number="))
for i in range(i,s+1):
    for k in range(i,s-1):
        print(" ")
    for j in range(1,2*i-1):
        print("*")