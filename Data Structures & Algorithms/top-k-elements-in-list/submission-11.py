class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:        
        # new_nums = Counter(nums)
        count = {}
        for i in nums:
            if i not in count:
                count[i] = 1
            else:
                count[i] += 1
        result = []
        for _ in range(k):
            max_key = None
            max_value = 0

            for key, value in count.items():
                if value > max_value:
                    max_value = value
                    max_key = key

            result.append(max_key)
            del count[max_key]

        return result



