class Travel:
    def __init__(self):
        self.hr = 0
        self.min = 0

    def getdata(self):
        self.hr = int(input("Enter no of hours: "))
        self.min = int(input("Enter no of minutes: "))

    def showdata(self):
        print("He traveled", self.hr, "Hours and", self.min, "Minutes")

    def add(self, p):
        t=Travel()
        t.hr=self.hr + p.hr
        t.min +=self.min + p.min
       # print("Total travel", t.hr, "Hours and", t.min, "Minutes")
        return t


obj1 = Travel()
print("--------Input Value of Object 1 ---------")
obj1.getdata()
print("----------Output Value of Object 1 -------")
obj1.showdata()

obj2 = Travel()
print("--------Input Value of Object 2 ---------")
obj2.getdata()
print("----------Output Value of Object 2 -------")
obj2.showdata()

print("---Total Hours and Minutes of obj1 and obj2---")
obj3=obj1.add(obj2)
obj3.showdata()
