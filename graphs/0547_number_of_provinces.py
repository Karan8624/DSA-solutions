
def findCircleNum(isConnected: List[List[int]]) -> int:
    from collections import deque

    prov = 0
    conec  = {}
    n = len(isConnected)
    for i in range(n):
        conec[i] = []
        for j in range(len(isConnected[i])):
            if isConnected[i][j] == 1:
                conec[i].append(j)

    print(conec)
    visited = set()
    q = deque()
    for i in range(n):
        if i in visited:
            continue
        prov += 1
        
        q.append(i)
        visited.add(i)
        while q:
            a = q.popleft()
            for k in conec[a]:
                if k in visited:
                    continue
                visited.add(k)
                q.append(k)
            
        
    return prov



