class Solution:
    def isPalindrome(self, s: str) -> bool:
        flag = True
        t = ""
        for char in s:
            if char.isalnum():
                t += char
        s = t.lower()
        l, r = 0, len(s) - 1
        while l <= r:
            if s[l] == s[r]:
                l+=1
                r-=1
                
            else:
                flag = False
                break
        return flag
        