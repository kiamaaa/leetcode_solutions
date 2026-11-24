class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        new_x = str(x)
        pal_x = new_x[::-1]
        if new_x == pal_x:
            return True
        else:
            return False    