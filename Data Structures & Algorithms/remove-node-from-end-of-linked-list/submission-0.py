
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        def reverse(head):
            tail = head
            prev = None

            while tail:
                temp = tail.next
                tail.next = prev
                prev = tail
                tail = temp

            return prev

        # Reverse the list
        head = reverse(head)

        # Remove the nth node
        dummy = ListNode(0, head)
        curr = dummy

        for i in range(n - 1):
            curr = curr.next

        curr.next = curr.next.next

        # Reverse back to original order
        return reverse(dummy.next)
