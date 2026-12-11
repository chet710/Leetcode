class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        result = set()
        print("result set --> ",result)
        for i in nums:
            if i in result:
                return True
            else:
                result.add(i)


        return False

