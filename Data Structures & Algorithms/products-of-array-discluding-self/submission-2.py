class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        print(nums)
        n = len(nums)
        print(n)
        out = []
        for i in range(n):
            print("i -->",i)
            prod = 1
            for j in range(n):
                if i == j:
                    continue
                else:
                    prod = prod * nums[j]
                print("j -->",j)
            out.append(prod)
        return out


        # out = []
        # n = len(nums)
        # res = [0] * n
        # pref = [0] * n
        # suff = [0] * n

        # print("res : ",res)
        # print("pref : ",pref)
        # print("suff : ",suff)

        # pref[0] = suff[n-1] = 1

        # print(pref)
        # print(suff)

        # return out





















        # print(nums)
        # leng = len(nums)
        # print("length : ",leng)
        # out =[]
        # i=0
        # while i != leng:
        #     while nums[i] in nums:
        #         multiplied_answer , curr = 1, nums[i+1]
        #         multiplied_answer = multiplied_answer * nums[i+1]
        #     i++
        # return out 