class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0 
        j = len(numbers)-1
        # print("target : ",target)

        # print("numbers : ",numbers)
        # dic = {}
        # for i,val in enumerate(numbers):
        #     dic[i+1] = val

        # print("dic : ", dic)
        result = []
        while i < j:
            if numbers[i] + numbers[j] > target:
                j -= 1
            elif numbers[i] + numbers[j] < target:
                i += 1
            else:
                result.append([i+1,j+1])
                break
        return result[0]

                

