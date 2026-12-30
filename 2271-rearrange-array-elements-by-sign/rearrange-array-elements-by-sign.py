class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        result=[0]*len(nums)
        i=0
        j=1
        for num in nums:
            if num>=0:
                result[i]=num
                i+=2
            else:
                result[j]=num
                j+=2
        return result       
        

        