# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # one node list and we just keep looping thru the list adding to the current list we have so we reuse the sorted order this would be 
        def merge(list1, list2):
            dummy = ListNode()
            tail = dummy
            curr1 = list1
            curr2 = list2
            while curr1 and curr2:
                if curr1.val <= curr2.val:
                    dummy.next = curr1
                    curr1 = curr1.next
                    dummy = dummy.next
                else:
                    dummy.next = curr2
                    curr2 = curr2.next
                    dummy = dummy.next
            if curr1:
                dummy.next = curr1
            if curr2:
                dummy.next = curr2
            return tail.next

        if not lists or len(lists) == 0:
            return None
        while len(lists) > 1:
            mergedlists = []
            for i in range(0,len(lists), 2):
                l1 = lists[i]
                l2 = lists[i+1] if (i+1) < len(lists) else None
                mergedlists.append(merge(l1,l2))
            lists = mergedlists
        return lists[0]

