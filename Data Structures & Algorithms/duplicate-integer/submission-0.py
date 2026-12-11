class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        print(nums)
        dups = []
        for i in nums :
            if i not in dups:
                dups.append(i)
            elif i in dups:
                return True
            else:
                break
        return False