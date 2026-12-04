import heapq

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.heap = []
        self.n = k
        nums = sorted(nums , reverse = True)
        if k < len(nums):
            for i in range(k):
                self.heap.append(nums[i])
        else:
            self.heap =  nums 
        self.heap.reverse()

    def add(self, val: int) -> int:

        if len(self.heap) < self.n or val >= self.heap[0] :
            heapq.heappush(self.heap ,val)
            if len(self.heap) > self.n: 
                heapq.heappop(self.heap)
        return self.heap[0]

    


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)