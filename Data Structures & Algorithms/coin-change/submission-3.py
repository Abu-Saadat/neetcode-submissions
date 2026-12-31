class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        memo = {}
        def getmin(amt):
            if amt == 0:
                return 0
            if amt in memo:
                return memo[amt]
            minn = float("inf")           
            for coin in coins:
                if (amt - coin)<0:
                    break
                minn = min(minn, 1+ getmin(amt-coin))
            memo[amt] = minn
            return minn
        result = getmin(amount)
        return result if result != float("inf") else -1