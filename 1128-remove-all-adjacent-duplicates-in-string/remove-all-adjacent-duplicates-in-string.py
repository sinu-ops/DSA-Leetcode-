class Solution(object):
    def removeDuplicates(self, s):
        stack=[]
        n=len(s)
        for i in s:
            if stack and  i == stack[-1]:
                stack.pop()
            else:
                stack.append(i)
           
            
        return "".join(stack)