class Solution(object):
    def removeDuplicates(self, s):
        """
        :type s: str
        :rtype: str
        """
        st=[]
        for ch in s:
            if len(st)==0:
                st.append(ch)
            elif st[-1]==ch:
                st.pop()
            else:
                st.append(ch)
        return "".join(st)
        