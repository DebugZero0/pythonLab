str=input("Enter a string: ")
count=0
a=['a','e','i','o','u'] 
for ele in str:
    if(ele in a):
        count+=1
print("No of vowels= ",count) 
