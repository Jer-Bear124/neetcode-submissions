class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxSum = nums[0]
        currSum = nums[0]

        for i in range(1, len(nums)):
            restartSum = nums[i]
            contSum = currSum + nums[i]
            currSum = max(contSum, restartSum)
            maxSum = max(maxSum, currSum)
        
        return maxSum