def lastStoneWeight(stones: list[int]) -> int:
    import heapq
    for n in range(len(stones)):
        stones[n] = -stones[n]
    heapq.heapify(stones)

    while len(stones) > 1:
        n = heapq.heappop(stones) - heapq.heappop(stones)
        if n != 0:
            heapq.heappush(stones ,n)
        
    if len(stones)>0:
        return -stones[0] 
    else:
        return 0