class Solution(object):
    def removeSubstring(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        ans='('*k+')'*k
        lst=list(s)
        res=[]
        i,j=0,0
        while i<len(s) :
            res.append(lst[i])
            j+=1
            if j>=2*k and "".join(res[-2*k:])==ans:
                res=res[:-2*k]
                j-=2*k
            i+=1
        return "".join(res)
