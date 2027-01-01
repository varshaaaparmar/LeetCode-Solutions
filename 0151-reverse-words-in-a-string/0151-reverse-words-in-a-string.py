class Solution(object):
    def reverseWords(self, s):
        char=s.split()
        char.reverse()
        return ' '.join(char)
    


        