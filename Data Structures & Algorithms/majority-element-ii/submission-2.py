class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # print("nums : ",nums)
        n = len(nums)

        # print("n/3", math.floor(n/3))
        dic = {}

        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] = dic[i] + 1

        # print("dic : ",dic.items())

        result = []
        for i , j in dic.items():
            # print("i : ",i)
            # print("j : ",j)
            if j > math.floor(n/3):
                result.append(i)

        # print("result : ",result)


        return result
        