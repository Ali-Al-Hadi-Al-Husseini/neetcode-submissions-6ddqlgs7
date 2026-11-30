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
                return curr_sum // 10, ListNode(curr_sum % 10 )

            reminder,child_node = helper(curr.next,curr2.next)
            curr_sum = reminder + curr.val + curr2.val

            new_node = ListNode(curr_sum % 10)
            new_node.next = child_node

            return curr_sum // 10, new_node


        n1 ,n2 = get_lenght(l1),get_lenght(l2)

        if n1 > n2 :
            head = ListNode(0)
            curr_node = head
            for _ in range(n1-n2 -1):
                curr_node.next= ListNode(0)
                curr_node = curr_node.next

            curr_node.next =l2
            l2 = head


        if n1 < n2 :
            head = ListNode(0)
            curr_node = head
            for _ in range(n2-n1 -1):
                curr_node.next= ListNode(0)
                curr_node = curr_node.next

            curr_node.next =l1
            l1 = head

        print(get_lenght(l1),get_lenght(l2))

        reminder , node = helper(l1,l2)
        if reminder:
            return ListNode(reminder,node)
        
        return node


def get_lenght(ll : ListNode) -> int:
    curr_node = ll 
    n = 0
    while curr_node:
        curr_node =curr_node.next
        n += 1

    return n



