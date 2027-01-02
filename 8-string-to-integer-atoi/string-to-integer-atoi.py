class Solution:
    def myAtoi(self, s: str) -> int:
        ans=0
        sign=1
        i=0
        while i<len(s) and s[i]==" ":
            i+=1
        if i<len(s) and (s[i]=="+" or s[i]=="-"):
            if s[i]=="-":
                sign=-1
            i+=1
        while i<len(s) and s[i].isdigit():
            ans=ans*10+int(s[i])
            i+=1
        ans=ans*sign
        if ans < -2**31:
            return -2**31
        elif ans > 2**31 - 1:
            return 2**31 - 1
        return ans