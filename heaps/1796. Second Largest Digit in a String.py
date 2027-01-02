class Solution:
    def secondHighest(self, s: str) -> int:
        import heapq
        heap = [-1]

        for i in range(len(s)):
            if s[i].isdigit():
                n = int(s[i])
                if heap[0] < n and n not in heap  :
                    heapq.heappush(heap,n)
                    if len(heap) > 2 :
                        heapq.heappop(heap)
        
        print(heap)
        if len(heap) < 2:
            return -1
        else:
            return heap[0]