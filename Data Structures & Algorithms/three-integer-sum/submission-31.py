class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # print("nums : ",nums)
        leng = len(nums)
        # print("Length of nums : ",leng)
        result = []
        nums = sorted(nums)
        unique = []
        for i in range(len(nums)-2):
            j = i + 1
            k = len(nums)-1
            while j < k:
                target = nums[i] + nums[j] + nums[k]
                if target == 0:
                    result.append([nums[i],nums[j],nums[k]])
                    j += 1
                elif target > 0:
                    k -= 1
                else:
                    j += 1

        for i in result:
            if i not in unique:
                unique.append(i)

        # print("result :",result)
        # print("unique :",unique)
        return unique

        