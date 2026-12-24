class Solution:

    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        return max(
            self.helper(nums[1:]),
            self.helper(nums[:-1])
        )
    
    def helper(self,nums):
        prev,twohousesago = 0,0

        for n in nums:
            best = max(n+twohousesago, prev)

            twohousesago = prev
            prev = best
        return max(prev, twohousesago)
