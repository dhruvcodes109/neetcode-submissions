class Solution:
    
    
    def encode(self, strs: List[str]) -> str:
        enc_msg = ""
        for i in strs:
            enc_msg += str(len(i)) + "#" + i
        return enc_msg
    def decode(self, s: str) -> List[str]:
        
        dec_msg = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = s[i:j]
            dec_msg.append(s[j+1 : j+1+int(length)])
            i = j + 1 + int(length)
        
        return dec_msg