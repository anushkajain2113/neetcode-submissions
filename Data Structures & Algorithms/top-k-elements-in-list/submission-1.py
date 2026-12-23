class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Create a hash map to store the frequency of each number.
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        # create an empty min heap
        heap = []
        # for each number in frequency map
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for i in range (k):
            res.append(heapq.heappop(heap)[1])
        return res