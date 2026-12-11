class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        print(nums)
        print(target)
        seen={}
        i=0
        j=len(nums)-1
        for i,val in enumerate(nums):
            print(f"i = {i}, val = {val}")
            compliment = target - val 
            print("compliment is : ",compliment)
            if compliment in seen:
                j = seen[compliment]   # find the index of the complement number we saw earlier
                k = i                  # current index
                return [j, k]

            seen[val] = i
        # seen=[]
        # dict = {
        #     0: 4
        # }
        # dict[5] = 2
        # dict["hell"] = "hello"
        # print(dict[5])

        return seen