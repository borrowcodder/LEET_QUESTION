# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if head is None :
            return None 
        ptr=head
        temp=head.next
        while temp is not None :
            if temp.val != ptr.val:
                ptr=temp
                temp=temp.next
            else:
                ptr.next=temp.next
                temp=ptr.next
        return head