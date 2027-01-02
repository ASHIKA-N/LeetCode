class Solution:
    def secondHighest(self, s: str) -> int:
        num=["0","1","2","3","4","5","6","7","8","9"]
        f=float("-inf")
        se=float("-inf")
        arr=[]
        for dig in s:
            if dig in num and int(dig)>f:
                se=f
                f=int(dig)
            elif dig in num and f>int(dig)>se:
                se=int(dig)
        return se if se!=float("-inf") else -1

            


