class Solution(object):
    def missingNumber(self, nums):
        nums.sort()
        n=len(nums)
        for i in range(0,n+1):
            if i in nums:
                i +=1
            else:
                return i
        
        