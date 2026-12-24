class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # # print("nums : ",nums)
        # new_nums = list(set(nums))
        # new_nums = sorted(new_nums)
        # print("sum new_nums : ",sum(new_nums))

        # # print("min new_nums : ",min(new_nums))
        # # print("max new_nums : ",max(new_nums))

        # if new_nums[0] == 1:
        #     for i in range(len(new_nums)-1):
        #         if new_nums[i+1] - new_nums[i] == 1:
        #             continue
        #         else:
        #             return new_nums[i]+1 

        # if max(new_nums) == 0:
        #     return 1
        #     # for i in range(len(new_nums)-1):
        #     #     if new_nums[i+1] - new_nums[i] == 1:
        #     #         continue
        
        # if sum(new_nums) < 0:
        #     return 1

        # if new_nums[0] < 0:
        #     for i in range(len(new_nums)-1):
        #         if new_nums[i] < 0:
        #             continue
        #         if new_nums[i+1] - new_nums[i] == 1:
        #             continue
        #         # if new_nums[i+1] - new_nums[i] == 0:
        #         #     continue
        #         else:
        #             return new_nums[i]+1

        # if new_nums[0] > 0 and new_nums[0] != 1:
        #     return 1
        
        num_set = set(nums)
        smallest = 1

        while smallest in num_set:
            smallest += 1
        return smallest
        