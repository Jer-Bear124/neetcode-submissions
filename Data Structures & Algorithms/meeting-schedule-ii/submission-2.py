import heapq

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        intervals.sort(key=lambda a : a.start)

        min_heap = [] 

        for interval in intervals: 
            if min_heap  and min_heap[0] <= interval.start: 
                heapq.heappop(min_heap)
            heapq.heappush(min_heap, interval.end)

        return len(min_heap)

        # meetingRooms = 0
        # #we're going for a minheap implementation here:
        # intervals.sort(key=lambda a : a.start)
        
        # min_heap = [] 

        # for i in range(len(intervals)):
        #     heapq.heappush(min_heap, 
        #                 (intervals[i].start, intervals[i].end)
        #                 )
        
        # while min_heap:
        #     # peek at the head, which is the min value:
        #     # and compare the end value to the head  values of the children, which are 2*i + 1 and 2*i + 2
        #     min_head_end = min_heap[0][1]
        #     if len(min_heap) > 1:
        #         child_small_start = min_heap[1][0]
        #     if len(min_heap) > 2:
        #         child_big_start = min_heap[2][0]

        #     if min_head_end > child_small_start or min_head_end > child_big_start:
        #         meetingRooms += 1
            
        #     heapq.heappop(min_heap)

        # return meetingRooms
