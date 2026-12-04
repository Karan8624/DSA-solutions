class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        sets = []
        leave = []
        for e in edges:
            v1 = -1
            v2 = -1
            for n in range(len(sets)):
                if e[0] in sets[n]:
                    v1 = n
                if e[1] in sets[n]:
                    v2 = n
            if v1 == -1 and v2 == -1:
                temp = set()
                temp.add(e[0])
                temp.add(e[1])
                sets.append(temp)
                continue
            if v1 == v2:
                leave.append(e)
                continue 
            if v1 == -1 and v2 !=  -1:
                sets[v2].add(e[0])
            elif v1 != -1 and v2 == -1:
                sets[v1].add(e[1])
            elif v1 != -1 and v2 != -1:
                sets[v1].update(sets[v2])
                sets.remove(sets[v2])
        if len(leave) == 1:
            return leave[0]
        else:
            return leave


                    


        