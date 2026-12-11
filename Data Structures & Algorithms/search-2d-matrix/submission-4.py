class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        print("Matrix --> ",matrix)
        print("Target --> ",target)

        # print(matrix[0][1])

        l = 0
        r = len(matrix)-1
        # leng = len(matrix[1])
        # print(leng)
        if len(matrix) == 1:
            l = matrix[0][0]
            r = len(matrix[0])-1

            if matrix[0][0]==target:
                return True

            while l<=r:
                mid = (l+r)//2
                if matrix[0][mid] < target:
                    l = mid + 1
                elif matrix[0][mid] > target:
                    r = mid - 1
                elif matrix[0][mid] == target:
                    return True

        while l <= r:
            mid = (l+r)//2
            if matrix[mid][0] < target:
                list_r = len(matrix[mid])-1
                if matrix[mid][list_r] == target:
                    return True
                if matrix[mid][list_r] > target:
                    while list_r != 0:
                        print("inside while")
                        if matrix[mid][list_r] == target:
                            return True
                        else:
                            list_r = list_r-1
                l = mid + 1

            elif matrix[mid][0] > target:
                r = mid - 1

            elif matrix[mid][0] == target:
                return True
            


            


        return False