class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        lces_int = 0
        lces_set = set()

        for num in nums:
            lces_set.add(num)

        for element in lces_set:
            if element - 1 not in lces_set:
                curr_element = element
                curr_streak = 1

                while curr_element + 1 in lces_set:
                    curr_streak += 1
                    curr_element += 1

                lces_int = max(lces_int, curr_streak)
        return lces_int