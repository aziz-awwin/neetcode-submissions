'''
Version 3
Same idea as before, but we do not change the list anymore.
We keep two numbers: the tallest wall seen so far on the left (left_best)
and on the right (right_best). We always move the side with the shorter wall.
If the new wall is lower than its best number, water fills the gap.
Otherwise, that wall becomes the new best number.
'''
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        right = n - 1
        left = 0
        s = 0
        left_best = height[left]
        right_best =  height[right]

        while (right > left ) :
           if (height[right] > height[left]) :
               left += 1
               if (height[left] >= left_best ) :
                   left_best = height[left]
                   continue
               else :
                   s += left_best - height[left] 
                   
           else :
               right -= 1
               if (height[right] >= right_best ) :
                   right_best = height[right]
                   continue
               else :
                   s +=  right_best - height[right] 
                #    print(s)
                   
        
        # return  sum ([y-x for x,y in zip(output,height)]) 
        return  s    


        