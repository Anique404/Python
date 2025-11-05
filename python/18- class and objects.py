class student :   # class classname

    #create class Atributes
    name="Anique Azhar"
    rollno=13

    # create class methods
    def show(self):
        print("this is my first oop program")
        print("My name is=",self.name)
        print("My rollno is=", self.rollno)
        print("My marks is=", self.marks)   # we can also print instant variable in class

    @staticmethod
    def pri():   # if we donot write self than write @staticmethod
        print("hello")

ali=student()   # object
ali.marks=45
#print(ali)
ali.show()
print(ali.name)
print(ali.rollno)

# create instant attributes

ali.rollno=39
ali.name="Asad"

print(ali.name)
print(ali.rollno)
ali.pri()
