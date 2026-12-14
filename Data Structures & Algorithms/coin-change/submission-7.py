class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp= [float("inf") for _ in range(amount +1)]
        dp[0]= 0

        # def helper(curr):
        #     if curr < 0 :
        #         return float("inf")
        #     if dp[curr] != -1 :
        #         return dp[curr]


        #     coins_count = float("inf")
        #     for coin in coins:
        #         coins_count = min(helper(curr - coin),coins_count)

        #     dp[curr] =  1 + coins_count
        #     return 1 + coins_count


        # count = helper(amount) 
        for i in range(amount +1):
            for coin in coins:
                idx = i + coin
                if idx  > amount :
                    continue
                dp[idx] = min(dp[i] + 1,dp[idx])
                

        return dp[-1] if dp[-1] != float("inf") else -1 