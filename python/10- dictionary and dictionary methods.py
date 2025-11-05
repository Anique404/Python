# create a dictionary using {}

mydic={
    "babar":"batter",
    "imad" : "All rounder",
    "runs" : "[106,34]",
    "Asad" : "student",
    # we can also create a 2nd dictionary in the dictionary
    "2ndDic":{
        "sharukh":"actor",
        "depika":"actress",
    }

}
print(mydic['babar'])
print(mydic['runs'])
mydic['imad']= "bowler"
# we can also change the value
print(mydic['imad'])
print(mydic['2ndDic'])
# we can access the 2nd dictionry in this way
print(mydic['2ndDic']['depika'])


# dictionary methods

mydic={
    "babar":"batter",
    "imad" : "All rounder",
    "runs" : "[106,34]",
    "Asad" : "student",
    # we can also create a 2nd dictionary in the dictionary
    "2ndDic":{
        "sharukh":"actor",
        "depika":"actress",
    },
    1:4
}

print(mydic.keys())     # show the keys of the dictionary
print(mydic.values())   # show the values of the dictionary
print(mydic.items())    # show the keys and values of the dictionary

newvalues={
    "irfan": "myfriend",
    "babar" : "best batter"
}

# it give the new extra values
# it can change old to new values

mydic.update(newvalues)
print(mydic)

# they both give the same output
print(mydic["babar"])
print(mydic.get("babar"))

# but when we give the wrong input get funtion do not give the error

print(mydic.get("babar2"))   # it can give only None
print(mydic["babar2"])  # it can give the error

