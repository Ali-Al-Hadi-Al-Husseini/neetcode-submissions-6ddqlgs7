# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head1 = reverse_linked_list(l1)
        head2 = reverse_linked_list(l2)

        new_head = None
        remainder = 0
        
        
        while head1 or head2 or remainder:
            val1 = head1.val if head1 else 0
            val2 = head2.val if head2 else 0
            curr_sum = val1 + val2 + remainder
            remainder  = curr_sum // 10
            curr_node = ListNode(curr_sum % 10)
            curr_node.next = new_head 
            new_head = curr_node

            head1 = head1.next if head1 else None
            head2 = head2.next if head2 else None


        return new_head



def reverse_linked_list(ll):
    curr_node = ll
    prev_node = None

    while curr_node :
        next_node = curr_node.next

        curr_node.next = prev_node
        prev_node = curr_node 
        curr_node = next_node

    return prev_node

        