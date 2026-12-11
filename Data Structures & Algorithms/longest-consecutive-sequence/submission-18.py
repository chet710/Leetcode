class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        print("nums --> ",nums)
        len_of_list = len(nums)
        streak = []

        sort_nums = sorted(nums)
        print("sort_nums --> ", sort_nums)
        print("length of list --> ", len_of_list)
        # for i in nums:
        #     while 
        count = 0
        # for i in range(len(sort_nums)):
        #     if not streak:
        #         streak.append(sort_nums[i])
        #         count = count + 1

        #     if sort_nums[i] - sort_nums[i-1] == 1:
        #         streak.append(sort_nums[i])
        #         count = count + 1

        #     if sort_nums[i] in streak:
        #         continue

        #     if sort_nums[i] - sort_nums[i-1] != 1:
        #         curr = i

        curr = 1 
        last = len_of_list - 1
        max_seq = 1

        if len_of_list == 1:
            return 1

        if not nums:
            return 0

        while curr <= last:
            if not streak:
                streak.append(sort_nums[curr-1])
                count = count + 1

            if sort_nums[curr] == sort_nums[curr-1]:
                curr += 1
                continue

            if sort_nums[curr] - sort_nums[curr-1] == 1:
                streak.append(sort_nums[curr])
                count = count + 1

            elif sort_nums[curr] - sort_nums[curr-1] != 1:
                
                streak.clear()
                count = 0
                streak.append(sort_nums[curr])
                count = count + 1

            max_seq = max(count, max_seq)    
            curr = curr + 1

            
        print("streak --> ",streak)
        print("count --> ", count)
        print("max_seq --> ",max_seq)

        return max_seq


