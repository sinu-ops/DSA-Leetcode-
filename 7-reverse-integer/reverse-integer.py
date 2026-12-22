
class Solution:
    def reverse(self, x):
        rev = 0

        sign = -1 if x < 0 else 1
        x = abs(x)

        while x > 0:
            digit = x % 10

            # Check overflow before updating rev
            if rev > 214748364 or (rev == 214748364 and digit > (7 if sign == 1 else 8)):
                return 0

            rev = rev * 10 + digit
            x = x // 10

        return rev * sign




        
        