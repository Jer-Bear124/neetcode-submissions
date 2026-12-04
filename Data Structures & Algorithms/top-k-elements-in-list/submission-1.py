class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        ans = []
        n = len(nums)
        freq_buckets = [[] for _ in range(n + 1)]

        # Loop through and populate dictionary
        # Use element as the key
        for element in nums:
            freq_dict[element] = freq_dict.setdefault(element, 0) + 1

        # distribute into buckets by frequency
        for num, freq in freq_dict.items():
            freq_buckets[freq].append(num)

        # collect top k from highest freq down
        for freq in range(n, 0, -1):
            for num in freq_buckets[freq]:
                ans.append(num)
                if len(ans) == k:
                    return ans
        return ans 