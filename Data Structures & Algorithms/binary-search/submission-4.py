class Solution:
    def search(self, nums: List[int], target: int) -> int:
        print("Target --> ",target)
        print("Nums --> ",nums)

        i = 0
        j = len(nums) - 1

        

        while i <= j:
            mid = (i + j) // 2
            if nums[mid] == target:
                return mid
            if target > nums[mid]:
                i = mid + 1
            elif target < nums[mid]:
                j = mid - 1


        print("mid : ",mid)

        return -1
