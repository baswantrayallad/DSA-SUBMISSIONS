import heapq

class Solution:
    def minMeetingRooms(self, intervals):
        if not intervals:
            return 0

        intervals.sort(key=lambda x:x.start)

        min_heap=[]

        for meeting in intervals:
            start=meeting.start
            end=meeting.end

            if min_heap and min_heap[0] <= start:
                heapq.heappop(min_heap)

            heapq.heappush(min_heap, end)
        return len(min_heap)