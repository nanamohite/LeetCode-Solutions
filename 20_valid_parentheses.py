
def isValid(s: str) -> bool:
    stack = []

    brackets = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:
        if char in brackets.values():
            stack.append(char)
        else:
            if not stack or stack[-1] != brackets[char]:
                return False

            stack.pop()

    return len(stack) == 0


# Test cases
s = input("Enter brackets: ")

if isValid(s):
    print("Output: True (Valid Parentheses)")
else:
    print("Output: False (Invalid Parentheses)")
