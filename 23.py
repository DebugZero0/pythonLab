s1=input("Enter a string: ")
s2=input("Enter another string: ")
#check if two strings are isomorphic or not
def are_isomorphic(str1, str2):
    if len(str1) != len(str2):
        return False

    mapping = {}
    mapped_chars = set()

    for char1, char2 in zip(str1, str2):
        if char1 in mapping:
            if mapping[char1] != char2:
                return False
        else:
            if char2 in mapped_chars:
                return False
            mapping[char1] = char2
            mapped_chars.add(char2)

    return True
result = are_isomorphic(s1, s2)
if result:
    print("The strings are isomorphic.")
else:
    print("The strings are not isomorphic.")