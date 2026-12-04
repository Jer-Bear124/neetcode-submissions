class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_dict = {}

        for string in strs:
            alpha_count = [0] * 26
            for char in string:
                alpha_count[ord(char) - ord('a')] += 1
            key = tuple(alpha_count)
            if key not in ana_dict:
                ana_dict[key] = [string]
            else:
                ana_dict[key].append(string)
        return [group_ana for group_ana in ana_dict.values()]
        