class Solution:
    def maxArea(self, height: List[int]) -> int:
        
        maxWater = 0 #update when new maxArea is found
        l = 0 
        r = len(height) - 1

        while l < r:
            distance = r - l
            if height[l] < height[r]:
                currWater = height[l] * distance
                l += 1
            elif height[r] <= height[l]:
                currWater = height[r] * distance
                r -= 1
            # else: # if equal, doesn't really matter (dunno if I need to include this honestly)
            #     currWater = height[r] * distance

            #check max
            maxWater = max(maxWater, currWater)

        return maxWater
