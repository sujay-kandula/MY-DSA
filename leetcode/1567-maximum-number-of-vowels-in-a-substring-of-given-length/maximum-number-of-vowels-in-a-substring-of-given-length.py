class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        l=[]
        countv=0
        maxv=0
        for i in s:
            if len(l)<k:
                if i in "aeiou":
                    countv+=1
                l.append(i)
            else:
                if l.pop(0) in "aeiou":
                    countv-=1
                if i in "aeiou":
                    countv+=1
                l.append(i)
            maxv=max(maxv,countv)
        return maxv

            
            