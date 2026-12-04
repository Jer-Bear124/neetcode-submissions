class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = [] #will contain all sets of triplets
        # 3 pointers
        # set left right pointers within the loop, resets everytime
        # l = 1    # left pointer
        # r = len(nums) - 1  #right pointer

        # sort array
        nums.sort()

        for idx, gnd in enumerate(nums):
            if gnd > 0: 
                break # all remaining numbers are positive and thus cannot be zero
            if idx > 0 and gnd == nums[idx - 1]: 
                continue # same gnd as previous index
            
            l, r = idx + 1, len(nums) - 1
            while l < r:
                threeSum = gnd + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([gnd, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res
