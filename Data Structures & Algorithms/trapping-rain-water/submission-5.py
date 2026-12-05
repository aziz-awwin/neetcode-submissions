'''
Version 1 (uses extra memory)

- Put one marker at the left end and one at the right end.
- Look at the two walls the markers point to. The shorter one is the "limit",
  because water can never rise higher than the shorter side.
- Move the marker of the shorter wall one step inward.
  - If the new wall is lower than or equal to the limit, water fills the gap
    up to the limit. Raise that wall to the limit height.
  - If the new wall is higher than the limit, compare it with the wall at the
    other marker. The shorter of the two becomes the new limit. We only ever
    move the marker attached to the limit, so the other side stays in place.
- Repeat until the two markers meet.
- At the end, compare the changed copy of the list with the original list.
  The total difference is the water.

Version 2 (uses no extra memory)

- Same idea, but instead of keeping a copy, add the water to a running total
  every time a gap is filled.
- Return the total at the end.

Note:
- If you see "Output limit exceeded", it is because of print().
  Remove or comment out the print lines.

'''
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        # output = height.copy()
        right = n - 1
        left = 0
        min_ = 0 
        s = 0

        while (right > left ) :
           if (height[right] > height[left]) :
               min_ = height[left]
               left += 1
               if (height[left] >= min_ ) :
                   continue
               else :
                   s +=   min_ - height[left] 
                #    print ( min_ - height[left] )
                #    print(s)
                   height[left] = min_

                  
                   
           else :
               min_ = height[right]
               right -= 1
               if (height[right] >= min_ ) :
                   continue
               else :
                   s +=  min_ - height[right] 
                   height[right] = min_
                #    print(s)
                   
        
        # return  sum ([y-x for x,y in zip(output,height)]) 
        return  s    


        