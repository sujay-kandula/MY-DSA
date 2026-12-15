# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeElements(self, head, val):
        prev = None
        temp = head
        while temp != None:
            if temp.val == val:

                if prev == None:
                    head = temp.next

                else:
                    prev.next = temp.next

                temp = temp.next

            else:
                prev = temp
                temp = temp.next

        return head
        