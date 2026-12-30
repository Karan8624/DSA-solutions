class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        ans  = [float('inf'),-1]
        for i in range(len(drones)):
            dist = abs(target[0] - drones[i][0]) + abs(target[1] - drones[i][1])
            if dist <= drones[i][2]:
                if ans[0] > dist:
                    ans[0] = dist
                    ans[1]  = i

        return ans[1]