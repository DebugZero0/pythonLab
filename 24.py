s=input("Enter a string: ")
#check all permutations of a string
def permute(s, l, r):
    if l == r:
        print("".join(s))
    else:
        for i in range(l, r + 1):
            s[l], s[i] = s[i], s[l]  # swap
            permute(s, l + 1, r)
            s[l], s[i] = s[i], s[l]  # backtrack

permute(list(s), 0, len(s) - 1) 
