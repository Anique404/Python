"""
Email=input("Enter your Email : ")
j,d,k=0,0,0
if len(Email) >= 6:
    if Email[0].isalpha():
        if "@" in Email and Email.count("@") == 1:
            if (Email[-3] == ".") ^ (Email[-4] == "."):
                for i in Email:
                    if i==i.isspace():
                        j = 1
                    elif i.isalpha():
                        if i==i.upper() :
                            k=1
                    elif (i == "_") or (i == ".") or (i == "@"):
                        continue
                    elif i.isdigit():
                        continue
                    else:
                        d = 1
                if j == 1 or d == 1 or k==1:
                    print("Wrong Email 5")
                else:
                    print("Right Email")
            else:
                print("Wrong Email 4")
        else:
            print("Wrong Email 3")
    else:
        print("Wrong Email 2")
else:
    print("Wrong Email 1")
"""
# they are same

# re means Regex
import re

# ^ it means start the email
# \ it means search the character
# ? it means only once a time in Email
# \w it means search a special the character
# $  it means search the  reverse index number

Email="^[a-z]+[\._]?+[a-z 0-9]+[@]\w+[.]\w{2,3}$"
user_input=input("Enter Email : ")

if re.search(Email,user_input):
    print("Right Email")
else:
    print("Wrong Email")
