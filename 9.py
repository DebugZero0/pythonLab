str=input("Enter a string: ")
#check substring
sub=input("Enter a substring: ") 
if sub in str:
    print(f"'{sub}' is present in '{str}'")
else:
    print(f"'{sub}' is not present in '{str}'") 
