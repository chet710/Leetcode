class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # print(nums)
        # out = []
        # has = list(sorted(set(nums)))
        
        # print(has)

        # if len(has) == 1:
        #     return 1

        # for i in range(len(has)):
        #     if i != len(has)-1:
        #         if has[i] + 1 == has[i+1] or has[i] == has[i-1] + 1:
        #             out.append(has[i])
        #         else:
        #             continue
        #     else:
        #         if has[i] == has[i-1] + 1:
        #             out.append(has[i])

        # # xyz = list(has)
        # # print(xyz)
        # print(out)

        # return len(out)

        # numSet = set(nums)
        # longest = 0
        # print(numSet)
        # for num in numSet:
        #     print("outer for loop Num is -> ",num)
        #     if (num - 1) not in numSet:
        #         print("(num - 1) inside IF checking if (num-1) present inside numSet -> ",num-1)
        #         length = 1
        #         while (num + length) in numSet:
        #             print("Num inside while loop -> ",num)
        #             print("length inside while before addition of 1 -> ",length)
        #             length = length+1
        #             print("length inside while after addition of 1 -> ",length)
        #         longest = max(length,longest)
        
        # return longest

        # res = 0
        # store = set(nums)

        # for num in nums:
        #     print(num)
        #     streak, curr = 0, num
        #     while curr in store:
        #         streak = streak + 1
        #         curr = curr + 1
        #     res = max(res, streak)
        # return res







        # print(set(nums))
        # sort = set(nums)
        # count = 0
        # new_sort = sorted(nums)
        # leng = len(nums)

        # if len(nums) == 1:
        #     return 1

        # print("length of nums : ",leng)
        # print("new_sort : ",new_sort)
        # for i in range(len(new_sort)):
        #     print(i)
        #     if i != leng -1:
        #         if new_sort[i] + 1 == new_sort[i+1]:
        #             count+=1
        #         if new_sort[i] == new_sort[i+1]:
        #             count = count + 1
        #             continue
        #     elif i == leng - 1 :

        # return count

        res = 0 
        sort = set(nums)
        print(sort)
        
        for num in sort:
            print(num)
            streak , curr = 0, num
            while curr in sort :
                streak = streak + 1
                curr = curr + 1
            res = max(streak,res)
        return res


        return 0