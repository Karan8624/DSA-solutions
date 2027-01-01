class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        ans = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                ans[j][i] = matrix[i][j]
        matrix[:] = ans
        for i in range(n):
            matrix[i] = matrix[i][::-1]

