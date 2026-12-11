class Solution:
    def findMin(self, nums: List[int]) -> int:
        print("nums --> ", nums)

        # count = 0
        # for i in range(len(nums)):
        #     if i != len(nums)-1:
        #         if nums[i] < nums[i+1]:
        #             count = count + 1
        #         else:
        #             break
        
        # if count+1 == len(nums):
        #     return nums[0]

        # return nums[count+1]
        # if len(nums) == 1:
        #     return nums[0]

        # l = 0 
        # r = len(nums) - 1

        # result = nums[0]

        # while l <= r:
        #     if nums[l] < nums[r]:
        #         result = min(result, nums[l])
        #         break

        #     mid = (l+r)//2
        #     result = min(result,nums[mid])
        #     if nums[mid] >= nums[l]:
        #         l = mid + 1
        #     else:
        #         r = mid - 1
        
        # return result

        # l,r = 0, len(nums) - 1

        # while l < r:
        #     mid = (l+r) // 2

        #     if nums[mid] > nums[r]:
        #         l = mid + 1

        #     else: 
        #         r = mid

        # return nums[l]

        l = 0 
        r = len(nums)-1
        result = nums[0]

        while l <= r:
            mid = (l+r)//2

            if nums[mid] <= nums[r]:
                result = min(result,nums[mid])
                r = mid - 1
            else:
                result = min(result,nums[mid])
                l = mid + 1

        return result

                