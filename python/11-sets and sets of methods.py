"""

# create a set using {}
set={1,2,3,4}
print(type(set))
print(set)

# this syntex create an epmty dictionry not set
num={ }
print(type(num))
print(num)

"""

# this syntex create a set

b=set()
# print(type(b))
# print(b)

# sets of methods

set={1,3,5,7}
set.add(4)
set.add(6)
set.add(4)  # sets cannot contain duplicate values
set.add((3,5,6)) # sets contain tupple in the list

# set.add([1,3,4])  # sets cannot contain list
# set.add({2:4})    # sets cannot contain dictionary

print(set)


# print(len(set))  # length of the set

set.remove(5)
# print(set) # remove the value from  the set

set.clear()
# print(set) # clear of the set


print(set.pop())