class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        q = []

        for key, val in count.items():
            heapq.heappush(q, (-val, key))
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(q)[1])
        
        return ans