class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        memo = {0:0}

        def mincoins(amt):
            if amt in memo:
                return memo[amt]
            minn = float("inf")
            for coin in coins:
                diff = amt - coin
                if diff < 0:
                    break
                minn = min(minn, 1+mincoins(diff))

            memo[amt] = minn
            return memo[amt]        
        
        
        
        result = mincoins(amount)
        if result < float("inf"):
            return result
        else: 
            return -1
