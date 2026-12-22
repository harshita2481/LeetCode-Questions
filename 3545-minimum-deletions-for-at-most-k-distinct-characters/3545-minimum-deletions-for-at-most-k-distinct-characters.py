class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d=dict()
        for i in s:
            d[i]=d.get(i,0)+1
        r=sorted(d.items(),key=lambda x:x[1])
        z=0
        need=len(d)-k
        ans=0
        while z<need:
            ans+=r[z][1]
            z+=1
        return ans



