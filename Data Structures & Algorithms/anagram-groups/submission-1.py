from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_groups = defaultdict(list)
        for a in strs:
            # initialize list of string size 26:
            char_list = [0] * 26
            #take the current character and loop through the word
            for c in a:
                char_list[ord(c) - ord('a')] += 1
            anagram_groups[tuple(char_list)].append(a)
            #add this character list as a key in defaultdict
        return list(anagram_groups.values())