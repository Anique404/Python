
while True:
    try:
    # trying handling to error
        print("Trying .......")
        a=int(input("enter a number="))   # if this is not right it will go to except
        c=1/a
        print(c)

    except ZeroDivisionError as e :
        print("Zero is not desible")
        print(e)
    except ValueError as e:
        print("Please enter a valid value")
    except Exception as e:                  # the value error and Exception are same
        print("you input result as error")
    else:
        print("you are successfull")      # if program run successfully than else execute
        exit()
    finally:         # it will always execute if the program rn or not or exit
        print("Done")

    """    
# raise value error
def  Number(a):
    try:
        return int(a) + 1
    except:
        raise ValueError("this is not good")


n=input("enter a number=")
m=Number(n)
print(m)

"""