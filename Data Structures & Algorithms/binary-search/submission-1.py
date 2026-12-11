class Solution:
    def search(self, nums: List[int], target: int) -> int:
        print("nums : ",nums)
        print("target : ",target)
        l,r = 0 , len(nums)-1
        print(f" l : {l} and r : {r}")

        
        while l<=r:
            mid = (l+r)//2
            if nums[mid] < target:
                l = mid + 1
            elif nums[mid] > target:
                r = mid - 1
            elif nums[mid] == target:
                return mid


        return -1