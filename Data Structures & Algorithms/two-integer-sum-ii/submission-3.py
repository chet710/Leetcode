class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # out = []
        # print("Target : ",target)
        # i = 0
        # j = len(numbers)-1

        # while i != j :
        #     if numbers[i]+numbers[j] == target:
        #         out.append(i+1)
        #         out.append(j+1)
        #         return out 
        #     elif numbers[i] + numbers[j] < target:
        #         i = i + 1
        #     elif numbers[i] + numbers[j] > target:
        #         j = j - 1


        # return out 

        l = 0
        r = len(numbers) - 1

        while l < r :
            if numbers[l] + numbers[r] == target:
                return [l + 1,r + 1]

            if numbers[r] + numbers[l] > target:
                r = r - 1

            if numbers[r] + numbers[l] < target:
                l = l + 1

            pass
                

