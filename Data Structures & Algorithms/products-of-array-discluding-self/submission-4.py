class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        print("nums --> ", nums)

        dic = {}
        le = len(nums) 
        l = 0
        # for i in range(le):
        #     dic[i] = 

        while l < le:
            dic[l] = 1
            for i in range(le):
                if i != l :
                    dic[l] = nums[i] * dic[l]
                if i == l:
                    continue
            l = l + 1
        
        print(dic)

        return list(dic.values())





















        # leng = len(nums)
        # out = []
        # print(leng)

        # for i in range(len(nums)):
        #     print(i)
        #     prod = 1
        #     for j in range(len(nums)):
        #         print("j --> ",j)
        #         if i == j:
        #             continue
        #         prod = prod * nums[j]
        #     out.append(prod)
        # return out 