class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        # my previous core intuition was wrong: what we should do instead is have 4 total pointers (use multiple for loops) or can do recursion (not as space efficient however) 
        # first sort the list to make it easier to search and know whether or not to move the left or right pointer
        output = []

        if not nums or len(nums) < 4: 
            return output

        nums.sort() #nums is now sorted 

        for i in range(len(nums) - 3): # to account for the minimum case of the len(nums) being size 4

            # optimization: early termination 
            if nums[i] + nums[i + 1] + nums[i + 2] + nums[i + 3] > target: 
                break


            if i > 0 and nums[i] == nums[i - 1]: 
                continue # handle the edge case
            for j in range(i+1, len(nums) - 2): 
                # the indexes need to be distinct, not the values themselves

                # further optimization of early termination: 
                if nums[i] + nums[j] + nums[j + 1] + nums[j + 2] > target: break # no point in advancing
                if nums[i] + nums[j] + nums[-2] + nums[-1] < target: continue # advance the j pointer further, since it isn't there yet
            
                if j > i + 1 and nums[j] == nums[j - 1]: 
                    continue # this is to handle an edge case like this: [2,2,2,2,2]

                target_diff = target - nums[i] - nums[j]
                
                left = j + 1
                right = len(nums) - 1
                while left < right: 
                    if nums[left] + nums[right] < target_diff:
                        left += 1
                    elif nums[left] + nums[right] > target_diff: 
                        right -= 1
                    else:
                        output.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        while left < right and nums[left] == nums[left - 1]: 
                            left += 1 # advance the left pointer again
            
        return output
                