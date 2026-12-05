"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x: x.start)
        q = []

        for interval in intervals:
            if q and interval.start >= q[0]:
                heapq.heappop(q)
            heapq.heappush(q, interval.end)
        
        return len(q)