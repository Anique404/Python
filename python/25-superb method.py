class Grandfather:
    myGrandfathername="saeed"

    def Grandfatherrname(self):
        print("I am a his Grand father")
class father(Grandfather):
    myfathername="Azhar"
    def fatherrname(self):

     #  This is the superb method

        super().Grandfatherrname()   # print Grandfather name
        print("I am a his father")

class son(father):
    myname="Anique"

    def sonname(self):

        #  This is the superb method

        super().fatherrname()     # print father name
        print(" And i am a son")

print("******  1st Base class *******")
obj=Grandfather()
print(obj.myGrandfathername)
obj.Grandfatherrname()

print("****** 2nd Base class *******")
obj1=father()
print(obj1.myGrandfathername)
obj1.Grandfatherrname()
print(obj1.myfathername)
obj1.fatherrname()

print("****** Derived class *******")
obj2=son()
print(obj2.myGrandfathername)
obj2.Grandfatherrname()
print(obj2.myfathername)
obj2.fatherrname()
print(obj2.myname)
obj2.sonname()