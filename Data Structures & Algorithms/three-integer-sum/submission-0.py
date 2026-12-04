class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums = sorted(nums) #sort the list
        triplets = []

        for i, anchor in enumerate(nums):
            if i > 0 and anchor == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                sum = anchor + nums[left] + nums[right]
                if sum == 0:
                    triplets.append([anchor, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1 
                elif sum < 0:
                    left += 1
                else:
                    right -= 1
        
        return triplets

