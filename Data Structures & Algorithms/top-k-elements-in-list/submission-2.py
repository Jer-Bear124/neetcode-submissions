from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        # my solution idea: 
        # hash map to collect the values 
        # then invert hash map to create buckets, we should know the frequency buckets, since we know we'll have at most len(nums) frequency 

        n = len(nums)
        hashMap = defaultdict(int)
        buckets = [[] for _ in range(n + 1)] # index will be the frequency 
        ans = [] 

        for x in nums: 
            hashMap[x] += 1 

        for key, value in hashMap.items(): 
            buckets[value].append(key)
         
        for i in range(n, 0, -1): #loop through the frequency buckets backwards
            for j in range(len(buckets[i])): 
                ans.append(buckets[i][j])
                if len(ans) == k: 
                    return ans
        
        return ans
