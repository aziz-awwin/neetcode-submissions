'''

1 st version :
 
1 st explanation :

1 pointer will begin from the left and the other from the right
and then we will caculate the surface here is the formula
min(heights[right],heights[left]) x (right - left)
here you notice the minimun is the one who controll the surface, 
so if we are at index i = left
so if heights[left] > heights[left + 1], we will not pick this one to calculate the new surface since the height decrease and the distance will decrease as well and new surface will be imposed by this new minimun
try num and zip in C

2 nd explanation : 
--> i have 2 bars one in the right and one in the left 
--> drop a bar mean move the pointer inward 
--> if i drop a bar/height mean i check all maximum surface that can be  produced by this bar
--> if i have 2 bars i drop one with the minumum height because because in the future the width become smaller and the most maximum height it's its height (the minimum one bar) and that mean i check the maximum surface can be produced by this bar.

--> what gurantee the last  surface is the maximum one :
because i stop  the pointers when they met in the same bar like pointing to the same position and what that mean, it mean each bar i have in my array  i check the maximum surfaces it can give me, and in my calculation max_surface variable i always stock on it the maximum one find so far.

-> check maximum surfaces of bar  mean if this bar (possibility of this bar) to produce surface larger than what i have now.

'''
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        right = n - 1
        left = 0 
        max_surface = 0
        moved = None
        while (left < right) : 
            if max_surface != 0 :
                if (moved == 'l' and heights[left] < heights[left - 1] ) :
                    left  += 1
                    moved = 'l'
                    continue
                if (moved == 'r' and heights[right] < heights[right + 1] ) :
                    right -= 1
                    moved = 'r'  
                    continue    

            surface_tmp = min(heights[right],heights[left])* (right-left)
            if (surface_tmp > max_surface) :
                max_surface = surface_tmp
            if (heights[right] > heights[left]) :
                left  += 1
                moved = 'l'
            else :
                right -= 1
                moved = 'r'  
        return max_surface








        