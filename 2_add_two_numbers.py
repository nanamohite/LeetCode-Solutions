
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry:

            a = l1.val if l1 else 0
            b = l2.val if l2 else 0

            total = a + b + carry

            carry = total // 10

            current.next = ListNode(total % 10)
            current = current.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next


# Create linked list
def createList(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Print linked list
def printList(head):
    while head:
        print(head.val, end=" ")
        head = head.next


# Input
l1 = createList([2, 4, 3])
l2 = createList([5, 6, 4])

# Solution
obj = Solution()
result = obj.addTwoNumbers(l1, l2)

# Output
print("Output:", end=" ")
printList(result)
