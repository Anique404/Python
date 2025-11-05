import pandas as pd

# list


dict={"a":[1,3,5,6],
      "b":[3,5,7,9]
      }
var=pd.DataFrame(dict)
print(var)
print(" ")

var["c"]=var["a"]+var["b"]
print(var)
print(type(var))
print(" ")
print(" ")


dict={"a":[1,13,5,16],
      "b":[3,5,7,9]
      }

var=pd.DataFrame(dict)
var["python"]=var["a"]<=var["b"]
var["python1"]=var["b"]<=var["a"]
print(var)