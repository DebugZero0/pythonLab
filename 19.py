str=input("Enter a string: ")
#Remove all punctuation characters from the string
import string
no_punct=""
for char in str:
    if char not in string.punctuation: 
        no_punct=no_punct+char
print(no_punct)