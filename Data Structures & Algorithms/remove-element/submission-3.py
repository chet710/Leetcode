class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        print("nums -> ",nums)
        print("val -> ", val)
        result = []
        for i,j in enumerate(nums):
            print("index being checked :",i)
            if j == val:
                print("j being removed ", j)
                result.append(i)
            
        print("result --> ",result)
        print("nums --> ",nums)

        dic = dict(enumerate(nums))
        print("dictionary -> ", dic)

        for i in result:
            del dic[i]

        print("new dictionary -> ", dic)

        vals = list(dic.values())
        print("vals:",vals)
        print("nums:",nums)

        nums[:] = vals 
        print("final nums:",nums)
        return len(nums)
        