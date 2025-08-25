str=input("Enter a string: ")
#Find frequency of each character in a string
freq={}
for char in str:
    if char in freq:
        freq[char]+=1
    else:
        freq[char]=1 
print("Character frequency in the string:")
#printing the frequency
for char,count in freq.items(): 
    print(f"{char}: {count}")
