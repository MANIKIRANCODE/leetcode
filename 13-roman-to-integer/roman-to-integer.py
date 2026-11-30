class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = list(s)
        previous = None
        cal = 0
        for i in s:
           
                if i == 'I':
                    cal += 1
                elif i == 'V':
                    if previous == 'I':
                        cal+=3
                    else:
                        cal += 5
                elif i == 'X':
                    if previous == 'I':
                        cal+=8
                    else:
                        cal += 10
                elif i == 'L':
                    if previous == 'X':
                        cal+=30
                    else:
                        cal += 50
                elif i == 'C':
                    if previous == 'X':
                        cal+=80
                    else:
                        cal += 100
                elif i == 'D':
                    if previous == 'C':
                        cal+= 300
                    else:
                        cal += 500
                elif i == 'M':
                    if previous == 'C':
                        cal+=800
                    else:
                        cal += 1000
            
                previous = i
            
        return cal
                
            
