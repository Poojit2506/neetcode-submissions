class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area = []
        left = 0
        right  = len(heights)-1


        while(left<right):
            if heights[left]<heights[right]:
                area.append(heights[left]*(right-left))
                left+=1
            elif heights[left]>heights[right]:
                area.append(heights[right]*(right-left))
                right-=1
            else:
                area.append(heights[right]*(right-left))
                left+=1
                right-=1

        
        return max(area)