class Solution(object):
    def maximumSaleItems(self, items, budget):
        n = len(items)
        dp = [0] * (budget + 1)
        mn = min(price for factor, price in items)

        for factor, price in items:
            cnt = sum(f % factor == 0 for f, p in items)

            for j in range(budget, price - 1, -1):
                dp[j] = max(dp[j], dp[j - price] + cnt)

        ans = 0
        for i in range(budget + 1):
            ans = max(ans, dp[i] + (budget - i) // mn)

        return ans