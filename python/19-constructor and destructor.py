import os
class student:
    def __init__(self):  # constructor
        print("I am constructor")
        a=10
        self.a=a

    def show(self):
       print(self.a)
       os.system("pause")
       obj2=student()
       obj2.disp()

    def disp(self):
        print("Display the name")

    def __del__(self):  # destructor
        print("I am Destructor")

obj=student()
os.system("pause")
obj.show()
os.system("pause")
obj.disp()
os.system("pause")