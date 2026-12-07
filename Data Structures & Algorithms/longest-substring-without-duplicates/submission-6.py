'''
Version 2 :

Same logic but shorter
'''
# abcdecefg
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # n = len(s)
        # if n == 0 or n ==1 :
        #     return n
        # set_ = set()    
        # left = 0
        # right = 1
        # set_.add(s[left])
        # o_max = 1
        # o = 0 
        # while right <= n - 1 :
        #     if s[right] in set_ :
        #         o_max = max(o,o_max)
        #         set_.discard(s[left])
        #         left += 1
        #     else :
        #         set_.add(s[right])
        #         o = right - left + 1
        #         right += 1
        # o_max = max(o,o_max)  
        # return o_max  
        seen = set()
        left = 0
        best = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            best = max(best, right - left + 1)

        return best 



         



        