class NumArray:

    def __init__(self, nums: list[int]):
        self.arr =  nums
        self.first = [0] + self.arr[:]
        for i in range(1,len(self.arr)+1):
            self.first[i] += self.first[i-1]



    def sumRange(self, left: int, right: int) -> int:

        return self.first[right+1] - self.first[left]


