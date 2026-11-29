# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# follow up question oslution solving without reversing
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        

        def helper(curr: ListNode,curr2 :ListNode) -> (int , ListNode):
            if curr.next == None  and curr2.next == None :
                curr_sum = curr.val + curr2.val 
                remindar = 0
                if curr_sum >= 10:
                    remindar = curr_sum - (curr_sum % 10 )
                    curr_sum -= remindar

                curr_node = ListNode(curr_sum)
                return remindar // 10, curr_node

            next_node = curr
            next_node2 = curr2

            if next_node.next :
                next_node = next_node.next
            if next_node2.next:
                next_node2 = next_node2.next

            reminder,child_node = helper(next_node,next_node2)
            curr_sum = reminder + curr.val + curr2.val
            if curr_sum >= 10:
                reminder = curr_sum - (curr_sum % 10 )
                curr_sum -= reminder

            new_node = ListNode(curr_sum)
            new_node.next =child_node

            return reminder // 10, new_node


        n1 ,n2 =get_lenght(l1),get_lenght(l2)
        curr_node = l1
        curr_node2 = l2


        if n1 > n2 :
            diff = n1 - n2 
            for _ in range(diff):
                curr_node = curr_node.next

        if n2 > n1 :
            diff = n2 - n1 
            for _ in range(diff):
                curr_node2 = curr_node2.next

        reminder , node = helper(curr_node,curr_node2)
        
        new_ll = None
        if n1 > n2:
            reminder,new_ll = sum_ll_with_num(l1,reminder,n1 - n2 - 1)
        if n2 > n1:
            reminder,new_ll = sum_ll_with_num(l2,reminder,n2 - n1 - 1)

        head = None

        if reminder:
            head = ListNode(reminder)
            if new_ll:
                head.next = new_ll
            else:
                head.next = node
                return head

        if new_ll:
            curr_node = new_ll
            while curr_node.next:
                curr_node =curr_node.next

            curr_node.next = node
            return head if head else new_ll 

        return node


def get_lenght(ll : ListNode) -> int:
    curr_node = ll 
    n = 0
    while curr_node:
        curr_node =curr_node.next
        n += 1

    return n

def sum_ll_with_num(ll,num,n):
    if n == 0 :
        curr_sum = num + ll.val
        remindar = 0
        if curr_sum >= 10:
            remindar = curr_sum - (curr_sum % 10 )
            curr_sum -= remindar

        return  remindar // 10, ListNode(curr_sum)

    reminder,child_node = sum_ll_with_num(ll.next,num,n-1)
    curr_sum = ll.val + reminder
    remindar = 0

    if curr_sum >= 10:
        remindar = curr_sum - (curr_sum % 10 )
        curr_sum -= remindar

    node = ListNode(curr_sum)
    node.next = child_node 

    return remindar // 10 ,node


