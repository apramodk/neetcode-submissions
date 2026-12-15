class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix) * len(matrix[0])
        d = len(matrix[0])

        l,r = 0, n-1

        while l <= r:
            mid = l + (r-l)//2
            i,j = mid//d, mid%d
            
            if matrix[i][j] == target:
                return True

            if matrix[i][j] < target:
                l = mid + 1
            else:
                r = mid - 1
        
        return False