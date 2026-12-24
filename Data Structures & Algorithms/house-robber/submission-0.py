class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return nums[0]
        
        nums[1] = max(nums[0],nums[1])
        
        for n in range(2,len(nums)):
            nums[n] = max(nums[n-1],nums[n-2]+nums[n])
        
        return nums[-1]