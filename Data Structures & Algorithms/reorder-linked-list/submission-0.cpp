/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    void reorderList(ListNode* head) {
        
        // Find midpoint
        // Keep track of midpoint
        // Have pointer go to the end
        // Reverse the pointers from the end to the middle, keep track of end node
        // Then use these 2 linked lists and splice together

        ListNode* midPtr = head;
        ListNode* endPtr = head; 

        while (endPtr->next) {
            midPtr = midPtr->next; 
            endPtr = endPtr->next;
            if (endPtr->next) {
                endPtr = endPtr->next; //This should ensure that we hit the ending node
            } 
        } 
        // Now we know that the midPtr will be at the middle
        // However, we need to change it up a bit to get the ending node
        std::cout << "endPtr value: " << endPtr->val << "\n";
        
        //Now we reverse the end to the middle:
        ListNode* currNode = midPtr;
        ListNode* prevNode = nullptr;
        ListNode* nextNode = nullptr;

        while (currNode != nullptr) {
            nextNode = currNode->next; 
            currNode->next = prevNode; 
            prevNode = currNode;
            currNode = nextNode;
        }
    
        // We now perform a merge of the two linked list
        ListNode sentinel = ListNode();
        ListNode* splicer; 
        ListNode* frontNext = head;
        ListNode* tailNext = endPtr;

        splicer = &sentinel;

        while (frontNext != nullptr) {
            splicer->next = frontNext; 
            frontNext = frontNext->next; 
            splicer = splicer->next;
            if (tailNext->next != nullptr) {
                splicer->next = tailNext; 
                tailNext = tailNext->next; 
                splicer = splicer->next; 
            }
        }

        sentinel.next = nullptr;
        return;
    }
};