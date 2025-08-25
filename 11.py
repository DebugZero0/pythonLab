str=input("Enter a string: ")
# Remove duplicate characters
result=""
for char in str:
    if char not in result:
        result+=char
print("String after removing duplicate characters:", result) 