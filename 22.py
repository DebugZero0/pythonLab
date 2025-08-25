s = input("Enter a string: ")

# Decode the run-length encoded string
def decode_rle(encoded_str):
    decoded_str = ""
    i = 0
    while i < len(encoded_str):
        char = encoded_str[i]   # first is character
        i += 1
        count = ""              # collect digits (in case of multi-digit counts)
        while i < len(encoded_str) and encoded_str[i].isdigit():
            count += encoded_str[i]
            i += 1
        decoded_str += char * int(count)
    return decoded_str

decoded_string = decode_rle(s)
print("Decoded string:", decoded_string)
