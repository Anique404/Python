list=[]
sum=0
n=int(input("enter a number of list elements= "))
for i in range(1,n+1):
    s=int(input("enter element="))
    sum=sum+s
    avg=sum/n
    list.append(s)
print(list)
print("the sum is=",sum)
print("the average is=",avg)