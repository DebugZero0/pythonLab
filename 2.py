#Check palindrome
str=input("Enter a string: ")
str2=str[::-1] #splicing 
if (str2==str):
    print(True)  
else:
    print(False) 
    