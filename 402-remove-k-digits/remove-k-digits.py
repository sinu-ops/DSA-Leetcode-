class Solution(object):
    def removeKdigits(self, num, k):
        stack=[]
        for i in num:
            while k>0 and stack and stack[-1] > i:
                stack.pop()
                k-=1
                

            stack.append(i)
        while k>0:
            stack.pop()
            k-=1
        while stack and stack[0] == "0":
            stack.pop(0)
        if not stack:
            return "0"
        return "".join(stack)


        
        