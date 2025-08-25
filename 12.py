str1=input("Enter a string: ")
str2=input("Enter another string: ")
# Check anagram 
if sorted(str1.replace(" ","").lower())==sorted(str2.replace(" ","").lower()):
    print("The strings are anagrams.")
else:
    print("The strings are not anagrams.")  