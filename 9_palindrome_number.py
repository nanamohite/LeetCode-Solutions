
class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_num = 0

        while x > reversed_num:
            digit = x % 10
            reversed_num = reversed_num * 10 + digit
            x = x // 10

        return x == reversed_num or x == reversed_num // 10


# Test the solution
obj = Solution()

print(obj.isPalindrome(121))   # True
print(obj.isPalindrome(-121))  # False
print(obj.isPalindrome(10))    # False
print(obj.isPalindrome(0))     # True
