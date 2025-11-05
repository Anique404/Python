# create a tuple using ()
tuple=(13,5,7,8)
print(tuple)
print(tuple[2])

# tuple[2]=3    we do not update the value
# print(tuple)

# tuple=(13) wrong way to declare a single element using tuple
tuple=(13,)    # right way to declare a single element using tuple
print(tuple)

t=() # empty tupple
print(t)

# tupple methods

t=(1,4,7,9,4,17,4)
print(t.count(4))     # it tells us how manu values in the tuple
print(t.index(17))  # it tell the value of index
