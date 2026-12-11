class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i=0
        j=len(numbers)-1
        while i<j:
            if numbers[i]+numbers[j] == target:
                return [i+1, j+1] 
            elif numbers[i] + numbers[j] > target:
                j = j-1
            else:
                i = i+1
        # for i in range(len(numbers)):
        #     if i != len(numbers)-1:
        #         j=i+1
        #         if numbers[i] + numbers[j] == target:
        #             out.append(numbers[i])
        #             out.append(numbers[j])

        # return out