class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights)-1
        most = 0
        while l<r:
            if heights[l]>heights[r]:
                most = max(most, (r-l)*(heights[r]))
                r-=1
            else:
                most = max(most, (r-l)*heights[l])
                l+=1
        return most
        
            
           