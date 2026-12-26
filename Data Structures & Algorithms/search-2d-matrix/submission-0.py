class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        len_r = len(matrix[0])
        len_c = len(matrix)
        l = 0
        r = (len_r*len_c)-1
        


        print(len_r,len_c)
        while l<=r:
            m = (l+r)//2
            row = m//len_r
            col = m%len_r
            if target>matrix[row][col]:
                l = m+1
            elif target<matrix[row][col]:
                r = m-1
            else:
                return True

        return False