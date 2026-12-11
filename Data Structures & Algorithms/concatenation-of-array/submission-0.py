class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        print("nums : %s",nums)

        nums_new = []

        # nums_new.append(nums)
        # nums_new.append(nums)
        nums_new = nums + nums
        print("nums_new --> %s",nums_new)
        # for i in nums:
        #     print("i --> %s",i)
        #     if i not in nums:
        #         nums.append(i)
        #     # else:
        #     #     break

        # print(nums)
        return nums_new
        