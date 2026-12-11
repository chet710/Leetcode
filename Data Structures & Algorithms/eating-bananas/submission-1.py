class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        print("Piles --> ",piles)
        print("h --> ",h)
        l = 1
        r = max(piles)

        print("Max --> ",r)

        #brute force 
        # for i in range(1,r+1):
        #     sum_total = 0
        #     for j in piles:
        #         sum_total = sum_total + math.ceil(j / i)
        #     if sum_total <= h:
        #         print(sum_total)
        #         return i


        #Binary search 
        result = r
        while l <= r:
            k = (l+r) // 2
            total_time = 0
            for pile in piles:
                total_time = total_time + math.ceil(pile/k)

            if total_time > h:
                l = k + 1
            elif total_time <= h:
                result = k
                r = k - 1
                # return k 

        
        return result