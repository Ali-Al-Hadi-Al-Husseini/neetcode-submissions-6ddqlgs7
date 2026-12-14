class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {0:0}

        def helper(curr):
            if curr in memo  :
                return memo[curr]
            if curr < 0 :
                return float("inf")


            coins_count = float("inf")
            for coin in coins:
                coins_count = min(helper(curr - coin),coins_count)

            memo[curr] =  1 + coins_count
            return 1 + coins_count


        count = helper(amount) 
        return count if count != float("inf") else -1 