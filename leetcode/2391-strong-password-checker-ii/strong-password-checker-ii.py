class Solution(object):
    def strongPasswordCheckerII(self, password):
        """
        :type password: str
        :rtype: bool
        """
        if len(password)>=8:
            symbols="!@#$%^&*()_-+"
            ucase=False
            lcase=False
            dcase=False
            scase=False
            for i in range(len(password)):
                if password[i].islower():
                    lcase=True
                if password[i].isupper():
                    ucase=True
                if password[i].isdigit():
                    dcase=True
                if password[i] in symbols:
                    scase=True
                if i<len(password)-1 and password[i]==password[i+1]:
                    return False
            if ucase and lcase and dcase and scase:
                return True
        return False
        