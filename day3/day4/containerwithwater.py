class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l=0
        r=len(heights)-1
        maxarea=0
        while(l<r):
            width=r-l
            height=min(heights[l],heights[r])
            area=width*height
            maxarea=max(maxarea,area)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return maxarea
    
obj=Solution()
print(obj.maxArea([2,3,4,9]))