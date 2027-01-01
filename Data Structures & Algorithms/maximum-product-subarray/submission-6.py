class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curmax,curmin = 1,1
        res = max(nums)  
        for n in nums:
            if n == 0:
                curmax,curmin = 1,1
                continue
            tmp = curmax
            curmax = max(curmax*n,curmin*n,n)
            curmin = min(tmp*n,curmin*n,n)
            res = max(res,curmax)
        return res
