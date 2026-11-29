'''

3 rd version :

'''
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        right = n - 1
        left = 0 
        max_surface =  min(heights[right],heights[left])* (right-left)
        while (left < right) : 
            if (heights[right] > heights[left]) :
                cur = left
                while heights[left] >= heights[cur] and cur < right :
                   cur += 1
                   if  cur == right :
                     break
                left = cur  
                      
            else :
                cur = right
                while heights[right] >= heights[cur] and cur > left :
                   cur -= 1
                   if  cur == left :
                       break
                right = cur  

            max_surface = max(max_surface , min(heights[right],heights[left])* (right-left))          
        return max_surface


    #     class Solution:
    # def maxArea(self, heights: List[int]) -> int:
    #     start = 0
    #     end = len(heights) - 1
    #     ans = min(heights[start], heights[end]) * (end - start)

    #     while start < end: 
    #         if heights[start] <= heights[end]:
    #             curr = start 
    #             while curr < end and heights[curr] <= heights[start]: 
    #                 curr += 1
    #             if curr == end: 
    #                 break
    #             start = curr
    #         else: 
    #             curr = end
    #             while curr > start and heights[curr] <= heights[end]: 
    #                 curr -= 1
    #             if curr == start: 
    #                 break
    #             end = curr
    #         ans = max(ans, min(heights[start], heights[end]) * (end - start))
        
    #     return ans








        