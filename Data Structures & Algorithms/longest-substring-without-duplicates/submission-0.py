class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        longest = 0
        sett = set()
        length = len(s)

        for r in range(length):
            while s[r] in sett:
                sett.remove(s[l])
                l += 1
            w = (r-l+1)
            longest = max(longest, w)
            sett.add(s[r])
        
        return longest