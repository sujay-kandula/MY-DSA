class Solution(object):
    def countSeniors(self, details):
        """
        :type details: List[str]
        :rtype: int
        """
        s=""
        count=0
        for i in details:
            s=i[-4]+i[-3]
            if int(s)>60:
                count+=1
        return count