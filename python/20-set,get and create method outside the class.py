"""
class student:
    def input(self):
        self.name=input("the name is=")
        self.rollno= input("the rollno is=")
    def output(self):
        return (self.name,self.rollno) # for two value return

    def put(self):
      return self.name   # for one value return

    def disp(self):
      return self.rollno

obj=student()
obj.input()
print(obj.output())
print(obj.put())
print(obj.disp())
"""

# create method outside the class
def inputdata(self):     # inputdata

    self.name = input("the name is=")
    self.rollno = input("the rollno is=")


def outputdata(self):  # outputdata
     print(self.name)
     print(self.rollno)

class student:
    getdata=inputdata
    display=outputdata

a=student()
a.getdata()
a.display()

