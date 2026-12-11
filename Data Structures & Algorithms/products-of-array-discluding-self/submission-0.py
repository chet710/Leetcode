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