class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        print(nums)
        print(k)
        # dic = {}
        lis = []
        # count = 0
        # for i in nums:
        #     print(i)
        #     if i not in dic:
        #         dic[i] = 1
        #     else:
        #         dic[i] += 1
        # print("DICT :",dic)
        #     # Step 2: define a function to fetch frequency of a key
        # def get_frequency(x):
        #     return dic[x]

        # # Step 3: sort keys by frequency (highest first)
        # keys = list(dic.keys())
        
        # print("keys :",keys)  # convert dict_keys to list
        # sorted_keys = sorted(keys, key=get_frequency, reverse=True)

        # print("Sorted keys : ",sorted_keys)
        # # Step 4: return top k keys
        # return sorted_keys[:k]
        length_of_list = len(nums)
        print("length of list --> ", length_of_list)

        dic = {}
        for i in nums:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] = dic[i] + 1

        # freq = [[] for i in range(len(nums)+1)]

        freq = []
        for i in range(len(nums)+1):
            freq.append([])

        for n,c in dic.items():
            freq[c].append(n)
        # for n in nums:
        #     dic[n] = 1 + dic.get(n, 0)
        print(dic)
        res = []
        for i in reversed(range(1,len(freq))):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

        # for i in reversed(range(1,length_of_list+1)):
        #     freq = dic.get(i,0)
        #         # lis.append(dic.values)
        #         # print(i)

        # print(freq)
        # return lis