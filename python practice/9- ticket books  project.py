class Bus:
    def availableseats(self):
        print("2,56,78,34,13")
    def  busname(self):
        print(self.name)
    def seat(self,seatno):
        self.seatno=seatno
        availableseats=[2,56,78,34,13]
        if(self.seatno in availableseats):
               print("Name",end="         ")
               print(self.person)
               print("Seat No", end="       ")
               print(self.seatno)
               print("Ticket Prrice",end="    ")
               print(self.price)
        else:
               print("Not Available")


obj=Bus()
print("Available seats",end="      ")
obj.availableseats()
obj.name="Daewoo"
obj.person=input("enter your name=")
seatno=int(input("enter seat no="))
obj.price=3000
print("*********   SadiqAbad To Islamabad  **********")
print("Bus Name",end="     ")
obj.busname()
obj.seat(seatno)






