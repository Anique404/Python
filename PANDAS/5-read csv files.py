import pandas as pd

print("read the csv file")
print("")
csv_1=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv")
print(csv_1)
print(" ")

print("read only rows")
print("")
csv_2=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",nrows=2)
print(csv_2)
print(" ")

print("read only col")
print("")
# you can also use col names
csv_3=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",usecols=[1,3])
print(csv_3)
print(" ")

print("skip the rows")
print("")
csv_4=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",skiprows=[1,3])
print(csv_4)
print(" ")

print("convert any col to index")
print("")
csv_5=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",index_col="Name")
print(csv_5)
print(" ")

print("convert any row to header and skipi the before rows")
print("")
csv_6=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",header=2)
print(csv_6)
print(" ")

print("Give the header new name and the before header will be the first row")
print("")
csv_7=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",names=["col1",
                                                                        "col2","col3","col4","col5"])
print(csv_7)
print(" ")

print("convert data type")
print("")
csv_8=pd.read_csv("C:\\Users\\waleed\\PycharmProjects\\pythonProject\\PANDAS\\Test.csv",dtype={"Marks":"float"})
print(csv_8)
print(" ")
