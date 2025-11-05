class father():
    name="Azhar"
    def fatherrname(self):
        print("I am a father")

class son(father):
    myname="Anique"

    def sonname(self):
        print("I am son")
print("****** Base class *******")
obj=father()
print(obj.name)
obj.fatherrname()

print("****** Derived class *******")
obj2=son()
print(obj2.name)
obj2.fatherrname()
print(obj2.myname)
obj2.sonname()