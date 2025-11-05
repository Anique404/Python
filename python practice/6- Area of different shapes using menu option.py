import os
def circle(x):
    return 3.14*x*x
def square(x):
    return x*x

def rectangle(x,y):
    return x*y

def triangle(x,y):
    return 0.5*x*y

while True:
    print(     "Menu option "     )
    print("1-Area of cirle")
    print("2-Area of square")
    print("3-Area of rectangle")
    print("4-Area of triangle")
    print("5-Exit")
    m=int(input("choose any option="))
    if(m==1):
        r=int(input("enter value of radius="))
        result=circle(r)
        print("the area of circle is=",result)
        os.system("pause")
    elif(m == 2):
            r = int(input("enter value of radius="))
            result = square(r)
            print("the area of circle is=", result)
            os.system("pause")
    elif(m == 3):
            l = int(input("enter value of length="))
            w = int(input("enter value of width="))
            result = rectangle(l,w)
            print("the area of circle is=", result)
            os.system("pause")
    elif(m == 4):
        l = int(input("enter value of length="))
        w = int(input("enter value of width="))
        result = triangle(l, w)
        print("the area of circle is=", result)
        os.system("pause")
    else :
        print("invalid option")
        os.system("pause")





