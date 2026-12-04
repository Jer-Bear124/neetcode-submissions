/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode(int x) : val(x), next(NULL) {}
 * };
 */
class Solution {
public:
    bool hasCycle(ListNode *head) {
       
       // ptr1 will jump 2 nodes, while ptr2 will jump 1 node per cycle
        ListNode* ptr1 = head; 
        ListNode* ptr2 = head; 

        while (ptr1 != nullptr && ptr1->next != nullptr) {

            //move ptr1 2 nodes
            ptr1 = ptr1->next->next; 
            //move ptr2 1 node
            ptr2 = ptr2->next;
            
            if (ptr1 == ptr2) {
                return true; // ptr1 and ptr2 have met up, and thus there is a cycle located in the linked list
            }
        
        }
        return false;
    }
};