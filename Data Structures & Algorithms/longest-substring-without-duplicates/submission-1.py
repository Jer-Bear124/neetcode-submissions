class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        max_len = 0 #global max length to keep up with 
        seen = set() #set of seen characters, if a duplicate is seen, advance the left pointer and remove the already seen character 
        left_ptr = 0 
        right_ptr = 0

        while right_ptr < len(s):
            # check the character the right_ptr is on and it's existence in the set
            if s[right_ptr] not in seen: 
                seen.add(s[right_ptr])
                # advance the right_ptr in this case:
                right_ptr += 1
                # check if the max_length has been beaten:
                new_len = right_ptr - left_ptr
                max_len = max(max_len, new_len)
            else: # if the character already exists in the set, advance the left pointer and remove that character from the set
                #instead of advancing the left pointer by one, advance the left pointer until it encounters the duplicate value
                while s[left_ptr] != s[right_ptr]: 
                    seen.remove(s[left_ptr])
                    left_ptr += 1
                # advance the left_ptr 
                seen.remove(s[right_ptr]) 
                left_ptr += 1

        print(seen)
        return max_len