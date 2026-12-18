class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:        
        # new_nums = Counter(nums)
        count = {}
        for i in nums:
            if i not in count:
                count[i] = 1
            else:
                count[i] += 1

        def max_key_func(count):
            max_val = max(count.values())
            max_key = None

            for key , value in count.items():
                # print("k : ", k)
                # print("v : ", v)
                if value == max_val:
                    max_key = key
                    return max_key
                # return 2

        # print("max_key : ",max_key)

        result = []

        for i in range(k):
            m = 0
            # print("count being sent : ",count)
            m = max_key_func(count)
            result.append(m)
            del count[m]

        return result



