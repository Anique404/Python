import pandas as pd
dic={
    "Name":["Anique","Irfan","Ahmad","Asad","Ryaan"],
    "RollNo":[42,34,30,40,20],
    "Marks":[84,80,75,80,60],
    "GPA":[3,2,3,2,4],
    "University":["QAU","Air","Nust","QAu","Peaz"]
}

var=pd.DataFrame(dic)
print(var)
var.to_csv("Test.csv",index=False)