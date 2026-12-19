class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        print("self.matrix : ",self.matrix)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # for row , column in enumerate(self.matrix):
        #     print("row : ",row)
        #     print("column : ",column)
        #     if row == row1:
        #         self.matrix[row][col1]
        #         result.append([row,])
        sum = 0
        for i in range(row1, row2+1):
            for j in range(col1, col2 + 1):
                sum = sum + self.matrix[i][j]

        return sum 


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)