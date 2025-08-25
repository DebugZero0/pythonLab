str=input("Enter a string: ")
#Fing first non-repeating character in a string
char_freq={}
for char in str:
    if char in char_freq:
        char_freq[char]+=1
    else:
        char_freq[char]=1
for char in str: 
    if char_freq[char]==1:
        print("First non-repeating character:",char)
        break
else:
    print("No non-repeating character found.")
