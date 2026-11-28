class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        new = s.split()
        last = new[-1]
        return len(last)