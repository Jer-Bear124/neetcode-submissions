class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # num_dict = {}

        # for i in range(len(nums)):
        #     complement = target - nums[i]
        #     if complement in num_dict:
        #         if i < num_dict[complement]:
        #             return [i, num_dict[complement]]
        #         else:
        #             return [num_dict[complement], i]
        #     num_dict[nums[i]] = i

#My new solution:
        diff_dict = defaultdict(int)


        for idx in range(len(nums)):
            
            if nums[idx] in diff_dict:
                return [diff_dict[nums[idx]], idx]

            diff = target - nums[idx]
            diff_dict[diff] = idx

