class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # print("nums : ",nums)
        # print("target : ",target)

        i = 0
        j = 0
        sumk = 0
        minel = len(nums) + 1
        while i < len(nums) and j != len(nums) :
            if nums[j] < target:
                if sumk < target:
                    sumk = sumk + nums[j]
                    j += 1
                if sumk >= target:
                    minel = min(minel , j - i)
                    sumk = 0
                    i += 1
                    j = i 
                
            else:                               # changed
                minel = 1                       # one element is enough
                break

        # print("minel : ", minel)
        # print("sumk : ", sumk)

        if minel == len(nums) + 1:              # changed: nothing found
            return 0
        else:
            return minel
            
        