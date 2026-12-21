class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # print("nums --> ", nums)
        n = len(nums)
        left = [1] * n     # left[i] = product of nums[0..i-1]
        right = [1] * n    
        # print("left --> ",left)
        # print("right : ",right)

        for i in range(1,n):
            left[i] = left[i-1] * nums[i-1]

        # print("left : ",left)

        for j in range(n-2, -1, -1):
            right[j] = right[j+1] * nums[j+1]
            
        # print("right : ",right)

        res = [1] * n
        for i in range(n):
            res[i] = left[i] * right[i]

        return res
