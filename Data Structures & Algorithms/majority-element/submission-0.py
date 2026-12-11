class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        print("nums --> ",nums)

        new = Counter(nums)
        print("new --> ",new)

        print("max --> ",max(new.values()))
        num = max(new.values())
        print("key --> ",new.items())

        for k,v in new.items():
            print("k -> ", k)
            print("v -> ", v)
            if v == num:
                return k


        return 0
        