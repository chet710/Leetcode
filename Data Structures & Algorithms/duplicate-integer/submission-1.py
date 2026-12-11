class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # print(nums)
        # dups = []
        # for i in nums :
        #     if i not in dups:
        #         dups.append(i)
        #     elif i in dups:
        #         return True
        #     else:
        #         break
        # return False

        print(nums)
        dups = []

        for i in range(len(nums)):
            if nums[i] not in dups:
                dups.append(nums[i])
            else:
                return True

        return False