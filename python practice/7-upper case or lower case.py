

ch=input("enter a character=")
if ch.islower():
    print("your character is lower case")
if ch.isupper():
        print("your character is upper case")



# convert Alphabet
ch=input("enter a character=")
a=ord(ch)   # convert character to ascii
if (ch>='a'  and  ch<='z' ):
    result = a-32
else:
    result = a + 32

print("converted Alphabet",chr(result))   # chr(result) cover ascii to character