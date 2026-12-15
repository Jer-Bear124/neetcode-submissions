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

        # get rid of trivial case first:
        if not intervals:
            return 0
        
        # will this array be sorted?
        # if not, I think we should sort the array using python built in function according to their start times: 
        intervals.sort(key = lambda a : a.start)

        # to keep track of the number of rooms, we will need a minheap
        minHeap = [] 

        # we should loop through the intervals, and push them to the heap
        # before we push onto heap, we should check whether or not the head of the heap is greater than the start of the meeting room time, this would indicate that multiple meeting rooms are simultaneously needed

        for interval in intervals:
            # check if the heap is non empty, and if the minimum heap value is less than the start time of the new value being pushed 
            if minHeap and minHeap[0] <= interval.start:
                heapq.heappop(minHeap)
            heapq.heappush(minHeap, interval.end)
        
        return len(minHeap)















        # intervals.sort(key=lambda a : a.start)

        # min_heap = [] 

        # for interval in intervals: 
        #     if min_heap  and min_heap[0] <= interval.start: 
        #         heapq.heappop(min_heap)
        #     heapq.heappush(min_heap, interval.end)

        # return len(min_heap)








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
