class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_hmap = {}
        t_hmap = {}

        for char in s:
            if char not in s_hmap:
                s_hmap[char] = 1
            else:
                s_hmap[char] += 1
        for char in t:
            if char not in t_hmap:
                t_hmap[char] = 1
            else:
                t_hmap[char] += 1
        
        #check membership and num
        for key, value in s_hmap.items():
            if key not in t_hmap:
                return False
            else:
                if s_hmap[key] != t_hmap[key]:
                    return False
        return True