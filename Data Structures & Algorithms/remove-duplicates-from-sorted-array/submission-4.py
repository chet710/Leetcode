class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        # 
        nums[:] = set(nums)
        # print("nums : ",nums)
        nums[:] = sorted(nums)
        # print("nums : ",nums)
        return len(nums)
        