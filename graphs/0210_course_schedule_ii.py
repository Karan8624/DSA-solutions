class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        p = prerequisites
        pre = {}
        numpre = {}
        for n in range(0,numCourses):
            numpre[n] = 0
            pre[n] = []

        for n in p:
            numpre[n[0]] += 1
            pre[n[1]].append(n[0])

        queue = deque()
        for k,c in numpre.items():
            if c == 0:
                queue.append(k)
        
        ans = []
        while len(queue) != 0:
            i = queue.popleft()
            ans.append(i)  
            for n in pre[i]:
                numpre[n] -= 1
                if numpre[n] == 0:
                    queue.append(n)
        
        check = []
        for k,c in numpre.items():
            if c != 0:
                return []
        return ans