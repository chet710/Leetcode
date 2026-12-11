class Solution:
    def findMin(self, nums: List[int]) -> int:
        print("nums --> ", nums)

        count = 0
        for i in range(len(nums)):
            if i != len(nums)-1:
                if nums[i] < nums[i+1]:
                    count = count + 1
                else:
                    break
        
        if count+1 == len(nums):
            return nums[0]
            
        return nums[count+1]