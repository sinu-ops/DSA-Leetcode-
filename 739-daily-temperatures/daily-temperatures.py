class Solution(object):
    def dailyTemperatures(self, temperatures):
        stack=[]
        n=len(temperatures)
        res=[0]*n
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                top=stack.pop()
                res[top]=i-top

            stack.append(i)
            



        
                




        return res
        
        