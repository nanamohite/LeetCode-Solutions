
def strStr(haystack, needle):
    for i in range(len(haystack) - len(needle) + 1):
        if haystack[i:i + len(needle)] == needle:
            return i
    return -1


haystack = input("Enter haystack: ")
needle = input("Enter needle: ")

result = strStr(haystack, needle)

print("Output:", result)
