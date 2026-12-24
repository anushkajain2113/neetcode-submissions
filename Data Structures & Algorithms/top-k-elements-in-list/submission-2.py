class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Create a dictinary to store the frequency of each number.
        count = {}
        # count the frequency if numbers 
        for num in nums:
            count[num] = 1 + count.get(num, 0)
        # create an empty min heap
        heap = []
        # for each number in frequency map
        for num in count:
            heapq.heappush(heap, (count[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for freq, num in heap:
            res.append(num)
        return res
