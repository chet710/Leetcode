class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        print(nums)
        print(k)
        dic = {}
        lis = []
        count = 0
        for i in nums:
            print(i)
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] += 1
        print("DICT :",dic)
            # Step 2: define a function to fetch frequency of a key
        def get_frequency(x):
            return dic[x]

        # Step 3: sort keys by frequency (highest first)
        keys = list(dic.keys())
        
        print("keys :",keys)  # convert dict_keys to list
        sorted_keys = sorted(keys, key=get_frequency, reverse=True)

        print("Sorted keys : ",sorted_keys)
        # Step 4: return top k keys
        return sorted_keys[:k]
        # return lis