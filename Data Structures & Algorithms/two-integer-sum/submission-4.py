class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        print(nums)
        print(target)
        # seen={}
        # i=0
        # j=len(nums)-1
        # for i,val in enumerate(nums):
        #     print(f"i = {i}, val = {val}")
        #     compliment = target - val 
        #     print("compliment is : ",compliment)
        #     if compliment in seen:
        #         print("inside if")
        #         j = seen[compliment]   # find the index of the complement number we saw earlier
        #         k = i                  # current index
        #         print("seen --> ",seen)
        #         return [j, k]

        #     seen[val] = i


        # return seen

        # l=0
        # r= len(nums)-1
        dic = {}

        # for index, val in enumerate(nums):
        #     dic[index] = val
        #     result = target - val 
        #     if result in dic:
        #         print("true")
        for index, val in enumerate(nums):
            print("index --> ",index)
            print("val --> ",val)
            x = target - val
            print("x --> ",x)

            if x in dic:
                j = dic[x]
                k = index
                return [j, k]
                # j = dic[x]
                # print("j -->", j)
            
            dic[val] = index
        print("dic --> ",dic)
        print("out dic --> ",list(dic.keys())) 

        # print(d[100])

        return list(dic.keys())




