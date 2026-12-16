class Solution:
    def findMin(self, nums: List[int]) -> int:
        

        # we would apply binary search here
        
        l = 0 
        r = len(nums) - 1

        while l < r: 
            mid = (l + r) // 2

            if nums[r] > nums[mid]: # either the min is mid or in the LHS 
                r = mid

            elif nums[r] < nums[mid]: #either the min is r or in the RHS
                l = mid + 1

        return nums[l]

        # while l < r: 
        #     mid = (l + r) // 2

        #     if nums[l] < nums[mid]: # left hand side sorted
        #         # check if nums[r] is less than or greater than nums[mid]
        #         if nums[r] < nums[mid]: #that means that right side smaller, search there
        #             l = mid + 1
        #         elif nums[r] > nums[mid]: # right hand side would only be larger, search left
        #             r = mid - 1
        #     elif nums[r] > nums[mid]: #RHS sorted 
        #         if nums[l] > nums[mid]: # smallest value should be in RHS
        #             l = mid + 1
        #         elif nums[l] < nums[mid]: # smallest value should be in LHS
        #             r = mid - 1
        
        # return nums[mid]