class Solution(object):
    def dailyTemperatures(self, temperatures):
        stack=[]
        n=len(temperatures)
        res=[0]*n
        for i,t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackT,stackIdx=stack.pop()
                res[stackIdx]=(i-stackIdx)
            stack.append([t,i])
                




        return res
        
        