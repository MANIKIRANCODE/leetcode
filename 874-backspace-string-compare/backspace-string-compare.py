class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        stack_S = []
        stack_T = []
        for i in s :
            if i == '#':
                if stack_S:
                    stack_S.pop()
            else:
                stack_S.append(i)
        for i in t:
            if i == '#':
                if stack_T:
                    stack_T.pop()
            else:
                stack_T.append(i)

        return stack_S == stack_T
        
