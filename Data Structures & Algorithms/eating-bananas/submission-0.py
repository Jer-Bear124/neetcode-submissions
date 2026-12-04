class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1 
        r = max(piles)
        result = r  #keep track

        while l <= r:
            k = l + ((r - l) // 2)
            # k will represent our midpoint search
            totalTime = 0 
            for p in piles:
                totalTime += math.ceil(float(p) / k)
            
            if totalTime <= h:
                result = k 
                r = k - 1
            else:
                l = k + 1
        return result
                       