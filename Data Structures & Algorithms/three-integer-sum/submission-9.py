class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        already_scanned = []
        result = []
        print(nums)
        new_nums=sorted(nums)
        print("After sorting :",new_nums)

        for i in range(len(new_nums)):
            if new_nums[i] not in already_scanned:
                already_scanned.append(new_nums[i])
                j = i+1
                k = len(new_nums)-1
                while j<=k:
                    target = new_nums[i] + new_nums[j] + new_nums[k]
                    if target == 0:
                        result.append([new_nums[i],new_nums[j],new_nums[k]])
                        j = j + 1
                        # while j < k and new_nums[j] == new_nums[j + 1]:
                        #     j += 1
                        # while j < k and new_nums[k] == new_nums[k - 1]:
                        #     k -= 1
                    if target < 0:
                        j = j + 1
                    if target > 0:
                        k = k - 1
                    if j == k :
                        break
            
            if new_nums[i] in already_scanned:
                continue  

        print("Already scanned :",already_scanned)
        print("Result :",result)

        seen = set()
        unique_result = []
        for r in result:
            t = tuple(r)
            if t not in seen:
                seen.add(t)
                unique_result.append(r)

        print(unique_result)
        return unique_result