class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stack = [] # tuples of (height, index)
        max_area = 0 #global tracker for max_area


        for idx, height in enumerate(heights):
            start = idx
            while stack and height < stack[-1][0]:
                #calculate 
                h, j = stack.pop()
                w = idx - j
                area = h * w
                max_area = max(max_area, area)
                start = j # if and when the top of the stack gets popped off, we set this start to it so we know how far back the indicies reach
            stack.append((height, start))
        
        while stack:
            h, j = stack.pop()
            w = n - j
            max_area = max(max_area, h * w)

        return max_area
        