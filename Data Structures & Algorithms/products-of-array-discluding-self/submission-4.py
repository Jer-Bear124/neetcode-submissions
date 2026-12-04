class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # build the result array:
        result = [0] * len(nums)
        
        # first pass
        pre_product_seen = 1
        for i in range(len(nums)):
            result[i] = pre_product_seen
            pre_product_seen *= nums[i]
        # second pass
        post_product_seen = 1
        for j in range(len(nums) - 1, -1, -1):
            result[j] *= post_product_seen
            post_product_seen *= nums[j]
        
        return result