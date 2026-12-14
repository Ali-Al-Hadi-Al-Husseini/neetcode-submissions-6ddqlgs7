class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp= [-1 for _ in range(amount +1)]
        dp[0]= 0

        def helper(curr):
            if curr < 0 :
                return float("inf")
            if dp[curr] != -1 :
                return dp[curr]


            coins_count = float("inf")
            for coin in coins:
                coins_count = min(helper(curr - coin),coins_count)

            dp[curr] =  1 + coins_count
            return 1 + coins_count


        count = helper(amount) 
        return count if count != float("inf") else -1 