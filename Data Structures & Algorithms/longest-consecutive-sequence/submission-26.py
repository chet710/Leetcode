class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        # print("nums --> ",nums)
        # print("sorted nums --> ",sorted(nums))
        sorted_nums = sorted(nums)
        unique_items = list(set(sorted_nums))
        sorted_unique_items = sorted(unique_items)
        # print("unique items : ",sorted(unique_items))
        # streak = set()
        if len(sorted_unique_items) == 1:
            return 1

        streak = 1
        result = 0
        for i in range(len(sorted_unique_items)-1):
            if sorted_unique_items[i] + 1 == sorted_unique_items[i+1]:
                streak += 1
            else:
                streak = 1
            result = max(result,streak)

        print("result : ",result)

        return result


