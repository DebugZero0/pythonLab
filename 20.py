str=input("Enter a string: ")
#Find all substrings of a given string
substrings=[]
for i in range(len(str)):
    for j in range(i+1,len(str)+1):
        substrings.append(str[i:j]) 
print(substrings)
