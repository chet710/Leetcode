class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        result = []
        for i,j in enumerate(nums):
            if j == val:
                result.append(i)
        dic = dict(enumerate(nums))
        for i in result:
            del dic[i]
        vals = list(dic.values())
        nums[:] = vals 
        return len(nums)
        