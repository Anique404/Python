import pandas as pd

# Insert the data

dict={"a":[1,3,5,6],
      "b":[3,5,7,9]
      }
var=pd.DataFrame(dict)
print(var)
print("")

var.insert(1,"python",[21,5,8,4])
print(var)

print("")
var["Java"]=var["a"][:2]
print(var)

# Delete Data

print(" ")
del var["b"]
print(var)
