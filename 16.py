str=input("Enter a string: ") 
#capitalize first and last character of the string
if len(str)>=2:
    str=str[0].upper()+str[1:-1]+str[-1].upper()
elif len(str)==1:
    str=str.upper() 
print("Modified string:",str)

