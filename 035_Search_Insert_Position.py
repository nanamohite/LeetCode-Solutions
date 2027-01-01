
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:

        left = 0
        right = len(nums)

        while left < right:

            mid = (left + right) // 2

            if nums[mid] < target:
                left = mid + 1

            else:
                right = mid

        return left


# Test cases
sol = Solution()

print(sol.searchInsert([1, 3, 5, 6], 5))  # Output: 2
print(sol.searchInsert([1, 3, 5, 6], 2))  # Output: 1
print(sol.searchInsert([1, 3, 5, 6], 7))  # Output: 4
print(sol.searchInsert([1, 3, 5, 6], 0))  # Output: 0
