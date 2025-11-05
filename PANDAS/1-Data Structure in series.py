import pandas as pd

# Pandas in list
'''
x=[2,5,8,9,6]
var=pd.Series(x,index=["a","b","c","d","e"],dtype="float",name="python")
print(var)
print(type(var))
# for one variable
print(var[2])
'''
# pandas in dictionary

dict={
    "name":["Python","c","java","c++"],
    "Rank":[1,4,2,3]
}
var=pd.Series(dict)
print(var)
print(type(var))

var=pd.Series(13,index=[1,2,3,4,5])
print(var)

# Pandas also work  for missing value it gives not a error

var1=pd.Series(12,index=[1,2,3,4,5])
var2=pd.Series(13,index=[1,2,3])
print(var1+var2)