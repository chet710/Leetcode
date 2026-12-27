class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # i = 0
        # j = len(nums)-1

        # print("nums : ",nums[k:])
        # print("nums2 : ",nums[:k])
        k = k % len(nums)

        # if len(nums) % 2 == 0:
        #     nums[:] = nums[k:] + nums[:k]
        # else:
        #     nums[:] = nums[k+1:] + nums[:k+1]
        nums[:] = nums[-k:] + nums[:-k]
        # print("nums : ",nums)

        return nums