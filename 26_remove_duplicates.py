def removeDuplicates(nums):
    i = 0
    for j in range(1, len(nums)):
        if nums[i] != nums[j]:
            i += 1
            nums[i] = nums[j]
    return i + 1

# Test it with a simple sorted list
nums = [1, 1, 2, 2, 3]
count = removeDuplicates(nums)

print("Unique count:", count)
print("Unique numbers:", nums[:count])
