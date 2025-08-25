str=input("Enter a string: ")
#Check if the string is panagram
alphabet=set("abcdefghijklmnopqrstuvwxyz")
str_set=set(str.lower())
if alphabet.issubset(str_set):
    print("The string is a panagram.")
else:
    print("The string is not a panagram.")
    