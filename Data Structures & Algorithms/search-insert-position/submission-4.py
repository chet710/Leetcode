class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:

        # print("target : ",target)
        # print("nums : ",nums[4:])

        l = 0
        r = len(nums) - 1

        if target > nums[-1]:     # largest
            return len(nums)

        if target < nums[0]:      # smallest
            return 0

        while l <= r:
            mid = (l+r) // 2

            if nums[mid] == target:
                return mid

            if mid == l:
                return mid + 1

            if target < nums[mid]:
                r = mid

            if target > nums[mid]:
                l = mid


        return 0
        