class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        print("prices : ",prices)

        print("max price : ", max(prices))

        print("lowest price : ", min(prices))
        max_profit = 0
        i = 0
        j = i + 1
        list_of_total_transactions = []
        max_profit = 0
        while j <= len(prices) - 1 :
            if prices[i] > prices[j]:
                i += 1
                j += 1
            elif prices[i] < prices[j]:
                list_of_total_transactions.append(prices[j]-prices[i])
                i += 1
                j += 1
            else:
                i += 1
                j += 1
        
        print("max_profit : ", list_of_total_transactions)
        sum = 0
        for i in list_of_total_transactions:
            sum = sum + i

        print("sum : ",sum)

        return sum
        