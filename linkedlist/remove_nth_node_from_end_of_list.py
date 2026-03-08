""" You are given the beginning of a linked list head, and an integer n.

Remove the nth node from the end of the list and return the beginning of the list.

Example 1:

Input: head = [1,2,3,4], n = 2

Output: [1,2,4]
Example 2:

Input: head = [5], n = 1

Output: []
Example 3:

Input: head = [1,2], n = 2

Output: [2]
Constraints:

The number of nodes in the list is sz.
1 <= sz <= 30
0 <= Node.val <= 100
1 <= n <= sz """

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    # O(1) Space, O(1) Time
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        left = dummy
        right = head

        while n > 0:
            right = right.next
            n-=1

        while right:
            left = left.next
            right = right.next

        left.next = left.next.next

        return dummy.next
    
if __name__ == "__main__":
    solved = False
    n5 = ListNode(5)
    n4 = ListNode(4,n5)
    n3 = ListNode(3,n4)
    n2 = ListNode(2,n3)
    n1 = ListNode(1,n2)

    sol = Solution()
    sol.removeNthFromEnd(n1, 2)

    goal = [1,2,4]
    i = 0
    while n1 != None:
        if n1.val == goal[i]:
            solved = True
            break
        else:
            i+=1
            n1 = n1.next
    
    print("Success" if solved else "Failed")

