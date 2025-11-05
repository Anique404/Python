#  arbitrary function
def show(*name):
    print(name)
    print(name[1])
    l=len(name)
    for i in range(l):
        print(name[i])

show("Ali","Asad","Anique","usman")

# default parameters

def dispaly(value="234"):
    print(value)

dispaly()
dispaly(100)

# recursion
def put(n):
     if(n==1 or n==0):
         return 1
     else:
         return (n*put(n-1))

x=put(4)
print(x)