class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        layout = {}
        costs = {}
        d = {}

        for i in range(1,n+1):
            layout[i] = []
            d[i] = float('inf')

        import heapq
        heap = [(0,k)]
        for e in times:
            layout[e[0]].append(e[1])
            costs[(e[0],e[1])] = e[2]

        d[k]  = 0
        while heap:
            t , u = heapq.heappop(heap)
            if t > d[u]:
                continue
            for n in layout[u]:
                new = costs[(u,n)] + t

                if new < d[n]:
                    d[n] = new
                    heapq.heappush(heap , (new,n))
        ans =  max(d.values())
        if ans == float('inf'):
            return -1
        else:
            return ans




        
        