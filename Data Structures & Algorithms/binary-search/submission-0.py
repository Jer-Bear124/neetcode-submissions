class Solution:
    def search(self, nums: List[int], target: int) -> int:
         # start in middle
        l = 0
        r = len(nums) - 1
        mid = r // 2

        # if nums[mid] == target:
        #     return mid

        while l <= r:
            if nums[mid] < target:
                l = mid + 1
                # update mid
                mid = (l + r) // 2
            elif nums[mid] > target:
                r = mid - 1
                #update mid
                mid = (r - l) // 2
            else: # nums[mid] == target
                return mid
        
        return -1       