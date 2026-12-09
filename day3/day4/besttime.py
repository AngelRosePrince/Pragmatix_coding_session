
class Solution(object):
    def maxProfit(self, prices):

        minprice = prices[0]
        maxpro = 0

        for i in range(1, len(prices)):
            currprice = prices[i]

            pro = currprice - minprice

            maxpro = max(maxpro, pro)

            minprice = min(minprice, currprice)

        return maxpro



obj = Solution()


prices = [7, 1, 5, 3, 6, 4]
result = obj.maxProfit(prices)

print(result)

