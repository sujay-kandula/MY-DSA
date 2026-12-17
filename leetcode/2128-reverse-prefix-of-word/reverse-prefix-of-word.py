class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """
        num=word.find(ch)
        st=[]
        for ch in range(num,-1,-1):
            st.append(word[ch])
        for ch in range(num+1,len(word)):
            st.append(word[ch])
        return "".join(st)