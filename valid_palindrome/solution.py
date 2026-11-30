class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        new_s = s.lower()
      
        alpha = "".join([char for char in new_s if char.isalnum()]) 
        alpha_pal = alpha[::-1]
        if alpha_pal == alpha:
            return True
        else:
            return False    

                     
        