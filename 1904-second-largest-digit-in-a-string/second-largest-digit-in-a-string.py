class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit():
                a.append(int(i))
        a=list(set(a))
        a.sort()
        if len(a) < 2:
            return -1
        else:
            return a[-2]