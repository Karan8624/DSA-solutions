"""class Solution:
    def hasValidPath(self, grid: list[list[str]]) -> bool:
        m = len(grid)
        n = len(grid[0])
        if grid[0][0] == ')' or grid[m-1][n-1] == '(':
            return False 
        i = 0
        j = 0
        o = 1
        c = 0
        def search(grid , i , j , o , c , m, n, ):
            if i == m-1 and j == n-1:
                if o == c:
                    return True
                else:
                    return False 
            if c > o:
                return False
            
            if i < m-1:
                if grid[i+1][j] == '(':
                    if search(grid , i+1 , j , o+1 ,c ,m , n):
                        return True 

                else:
                    if search(grid , i+1 , j, o ,c+1 ,m , n):
                        return True 
            
            if j < n-1:
                if grid[i][j+1] == '(':
                    if search(grid , i , j+1 , o+1 ,c ,m , n):
                        return True 
                else:
                    if search(grid , i , j+1 , o ,c+1 ,m , n):
                        return True 
                    

            

        if search(grid , i , j , o ,c ,m , n) == True:
            return True 
        else:
            return False 
        
            
            


"""

#the above failed in terms of time complexity

class Solution:
    def hasValidPath(self, grid: list[list[str]]) -> bool:
        m = len(grid)
        n = len(grid[0])
        if grid[0][0] == ')' or grid[m-1][n-1] == '(':
            return False 
        i = 0
        j = 0
        o = 1
        c = 0
        cache = set()

        def search(grid , i , j , o , c , m, n, ):
            
            if i == m-1 and j == n-1:
                if o == c:
                    return True
                else:
                    return False 
            if c > o:
                return False
            
            if (i,j,o-c) in cache:
                return False 
            
            cache.add((i , j, o-c))

            if i < m-1:
                if grid[i+1][j] == '(':
                    if search(grid , i+1 , j , o+1 ,c ,m , n):
                        return True 

                else:
                    if search(grid , i+1 , j, o ,c+1 ,m , n):
                        return True 
            
            if j < n-1:
                if grid[i][j+1] == '(':
                    if search(grid , i , j+1 , o+1 ,c ,m , n):
                        return True 
                else:
                    if search(grid , i , j+1 , o ,c+1 ,m , n):
                        return True 
                    

            

        if search(grid , i , j , o ,c ,m , n) == True:
            return True 
        else:
            return False 
        
            
            


