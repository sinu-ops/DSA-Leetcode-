class Solution(object):
    def moveZeroes(self, nums):
        L=0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i],nums[L] =nums[L],nums[i]
                L+=1



      
             

       
        