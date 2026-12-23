# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        temp=head
        count=0
        while temp :
            count+=1
            temp=temp.next
        if n== count:
            return head.next
        temp2=head
        for i in range(count-n-1):
            temp2=temp2.next
        temp2.next=temp2.next.next
        return head

        