import pandas as pd

# list

list=[(1,2),(4,5),(6,7)]
var=pd.DataFrame(list)
print(var)
print(type(var))


# pandas in dictionary

dict={
    "name":["Python","c","java","c++"],
    "Rank":[1,4,2,3],
    "Easy":[1,3,2,4]
}
var=pd.DataFrame(dict)
print(var)
print(type(var))

var=pd.DataFrame(dict,columns=["name","Easy"],index=["a","b","c","d"])
print(var)

print(" ")   # for space
print(var["name"][2])


