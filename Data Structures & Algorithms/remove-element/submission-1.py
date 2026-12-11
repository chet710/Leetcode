class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        print("nums -> ",nums)
        print("val -> ", val)

        # new = Counter(nums)
        # print("new initial --> ",new)
        # print("new --> ",new[val])

        # k = len(nums) - new[val]
        # print("k --> ",k)
        result = []
        for i,j in enumerate(nums):
            print("index being checked :",i)
            if j == val:
                print("j being removed ", j)
                # nums.remove(i)
                result.append(i)
            
        print("result --> ",result)
        print("nums --> ",nums)

        # for i in result:
        #     nums.pop(i)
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

        # ex = [1,2,3,4]

        # print("ex --> ",type(ex))
        # print("ex --> ",type(ex[:]))
        return len(nums)
        