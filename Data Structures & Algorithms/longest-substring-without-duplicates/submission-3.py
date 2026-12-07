'''
Version 1 :

The logic is to check the string element by element and append each one to a list/set.
The condition for appending an element to the list/set is that it is not already in it. Until we find a duplicate, we calculate the length of the current set, and we slide the left side of the window until the duplicate is removed.

We will choose a set because checking membership in a set is O(1) on average, whereas in a list it is O(n).
'''
# abcdecefg
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n == 0 or n ==1 :
            return n
        set_ = set()    
        left = 0
        right = 1
        set_.add(s[left])
        o_max = 1
        o = 0 
        while right <= n - 1 :
            if s[right] in set_ :
                o_max = max(o,o_max)
                set_.discard(s[left])
                left += 1
            else :
                set_.add(s[right])
                o = right - left + 1
                right += 1
        o_max = max(o,o_max)  
        return o_max   



         



        