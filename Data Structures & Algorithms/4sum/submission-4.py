class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        # print("nums : ",nums)
        # print("target : ",target)
        result = []
        nums = sorted(nums)
        # print("sorted nums : ",nums)
        for a in range(len(nums)-3):
            # print("i --> ", a)
            if a > 0 and nums[a] == nums[a - 1]:
                continue
            for b in range(a+1,len(nums)-2):
                # print(" j --> ", b)
                i = b + 1
                k = len(nums)-1
                while i < k :
                    sumt = nums[a] + nums[b] + nums[i] + nums[k]
                    if target == sumt:
                        result.append([nums[a],nums[b],nums[i],nums[k]])
                        i += 1
                    elif sumt > target:
                        k -= 1
                    elif sumt < target:
                        i += 1

        # print("result : ",result)

        unique = []
        for i in result:
            if i not in unique:
                unique.append(i)

        return unique
        