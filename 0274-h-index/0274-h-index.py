class Solution(object):
    def hIndex(self, citations):
        n=len(citations)
        count=[0]*(n+1)
        for i in citations:
            count[min(i,n)]+=1
        total=0
        for h in range(n,-1,-1):
            total+=count[h]
            if total>=h:
                return h
        return 0
        