class Grandfather:
    myGrandfathername="saeed"

    def Grandfatherrname(self):
        print("I am a his Grand father")
class father:
    myfathername="Azhar"
    def fatherrname(self):
        print("I am a his father")

class son(Grandfather,father):
    myname="Anique"

    def sonname(self):

        print(" And i am a son")

print("******  1st Base class *******")
obj=Grandfather()
print(obj.myGrandfathername)
obj.Grandfatherrname()

print("****** 2nd Base class *******")
obj1=father()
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