class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = 1
        for i in range(len(nums)):
            if  nums[count - 1] == nums[i]:
                continue  
            else:
                nums[count] = nums[i]
                count += 1
        return count        
               



        