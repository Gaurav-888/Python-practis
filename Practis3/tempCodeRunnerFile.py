eating_char(str1):
    str1 = "swiss"
    char_count = {}
    for char in str1:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    for char in str1:
        if char_count[char] == 1:
            return char
    return None
print(non_repeating_char("swiss"))