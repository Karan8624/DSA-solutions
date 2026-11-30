from collections import deque
def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
    p = prerequisites
    pre = {}
    numpre = {}
    for n in range(0,numCourses):
        numpre[n] = 0
        pre[n] = []

    for n in p:
        numpre[n[0]] += 1
        pre[n[1]].append(n[0])

    print(numpre)
    queue = deque()

    for k,c in numpre.items():
        if c == 0:
            queue.append(k)
    
    print("\n", queue)
    print("\n" , pre)
    i = 0
    while len(queue) != 0:
        i = queue.popleft()
    
        for n in pre[i]:
            numpre[n] -= 1
            if numpre[n] == 0:
                queue.append(n)
    
    print(numpre)

    check = []
    for k,c in numpre.items():
        if c != 0:
            return False
    return True 
    
canFinish(numCourses = 2 , prerequisites = [[0, 1]])