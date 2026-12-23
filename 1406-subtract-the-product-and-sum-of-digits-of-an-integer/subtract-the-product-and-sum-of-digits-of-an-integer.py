class Solution(object):
    def subtractProductAndSum(self, n):
        product=1
        total_sum=0
        while n > 0:
            digit = n %10 
            total_sum += digit
            product *= digit

            n = n//10

        return product - total_sum
        
        