class Solution(object):
    def nextGreaterElements(self, nums):
        stack=[]
        n=len(nums)
        res=[-1] * n
        for i in range(2*n):
            idx = i %n
            while stack and nums[idx] > nums[stack[-1]]:
                top = stack.pop()
                res[top] = nums[idx]
            if i < n:
                stack.append(idx)
        return res

        
        
        




        
        