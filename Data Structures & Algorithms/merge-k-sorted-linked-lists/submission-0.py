# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# given array k linked-lists lists
# each linked list sorted in ascending order 
# merge all linked-lists into one sorted linked-list and return it

# Idea
# Create a sentinel node to attach


class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists or len(lists) == 0: 
            return None 
        
        while len(lists) > 1: 
            subProblemList = [] 
            
            # we take the first two indices of the main lists variable:
            # do we need to check something here?: 
            # we need a for loop: 
            for i in range(0, len(lists), 2): # increment by two to get 2 of the linked lists at a time
                l1 = lists[i]  #should be fine here
                l2 = lists[i+1] if (i+1) < len(lists) else None #need to account for overflowing the list
                # now merge the two lists
                subProblemList.append(self.mergeTwoLists(l1, l2))
            #take the subProblemList and set it to the original lists variable (after doing a pass in the for loop, we should get a new list of one layer or merged lists)
            lists = subProblemList

        return lists[0] #this should return the ListNode of the finally merged list

    def mergeTwoLists(self, l1: ListNode, l2: ListNode) -> ListNode:
        #implement later
        sentinelNode = ListNode()
        tail = sentinelNode 

        while l1 and l2: 
            # value comparison 
            if l1.val < l2.val:
                tail.next= l1 
                l1 = l1.next 
            else: 
                tail.next = l2 
                l2 = l2.next
            tail = tail.next  
        if l1: 
            tail.next = l1 
        if l2:
            tail.next = l2 
        
        return sentinelNode.next

        

