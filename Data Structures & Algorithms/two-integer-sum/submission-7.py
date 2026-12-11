class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        print("nums : ",nums)
        print("target : ",target)
        pairs = []

        for i in range(len(nums)):
            pairs.append((nums[i],i))

        print ("pairs : ", pairs)

        new_pairs = sorted(pairs)

        print ("mew_pairs : ", new_pairs)

        for val , index in new_pairs:
            print("val :",val)
            print("index :",index)

        print(new_pairs[0][0])

        i = 0
        j = len(nums) - 1 
        while i < j:
            if new_pairs[i][0]+new_pairs[j][0]==target:
                print("logic total : ",new_pairs[i][0]+new_pairs[j][0])
                print("target : ",target)
                if new_pairs[i][1] > new_pairs[j][1]:
                    return [new_pairs[j][1],new_pairs[i][1]]
                else:
                    return [new_pairs[i][1],new_pairs[j][1]]
            if new_pairs[i][0]+new_pairs[j][0]<target:
                i = i + 1
            if new_pairs[i][0]+new_pairs[j][0]>target:
                j = j - 1
        return []




