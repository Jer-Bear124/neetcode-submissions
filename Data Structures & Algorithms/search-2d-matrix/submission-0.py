class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        tot_len = m * n

        # to index into the rows, do idx // n
        # ex: if 0, matrix[0][idx], if 5 matrix[1][idx - n], if 10, matrix[2][idx - 2n] 

        l = 0
        r = tot_len - 1

        while l <= r:
            m = l + ((r - l) // 2)
            # convert m into the specific array and index
            arr = m // n
            idx = m - (arr * n)

            if matrix[arr][idx] < target:
                l = m + 1
            elif matrix[arr][idx] > target:
                r = m - 1
            else:
                return True  
        return False
            