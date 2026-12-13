class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # how I'm going to approach this problem: 
        # example array nums = [4, 5 , 6, 7, 0, 1, 2] # target = 0
        #                      [|----------->,|------>]
        # technically, it's already sorted 
        # walk through 
        # mid = 7 
        # left = 4 
        # right 2
        # what we observe is that 7 > 0, we then take a look at left, 4 > 0, that means that it can't be in the left half of the array, so we start searching the right
        # increment set the new left to be mid + 1, right as is (for this example), and mid to be left + right // 2
        
        l = 0 
        r = len(nums) - 1 
        

        # if nums[mid] == target:
        #     return mid

        while l <= r: 
            mid = (l + r) // 2
            if nums[mid] == target: 
                return mid

            if nums[l] <= nums[mid]: #left side of array is sorted
                # check the sorted half
                if nums[l] <= target < nums[mid]: 
                    # we will know that the target is within the left half
                    r = mid - 1
                else: # target > nums[mid] need to search the right half 
                    l = mid + 1

            else: #nums[r] > nums[mid] right half guaranteed sorted
                if nums[r] >= target > nums[mid]: #guaranteed to be in right half 
                    l = mid + 1
                else: #would have to be in left half 
                    r = mid - 1
            
        # if nothing is found, return -1 
        return -1 
