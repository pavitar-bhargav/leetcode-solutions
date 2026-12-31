class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  
        if x < -INT_MAX:     
            return 0
        sign = -1 if x < 0 else 1
        x = abs(x)
        res = 0
        while x:
            x, digit = divmod(x, 10)
            if res > (INT_MAX - digit) // 10:
                return 0
            res = res * 10 + digit

        return sign * res