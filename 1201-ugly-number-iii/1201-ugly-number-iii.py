class Solution(object):
    def nthUglyNumber(self, n, a, b, c):

        ab = a * b // self.gcd(a, b)
        ac = a * c // self.gcd(a, c)
        bc = b * c // self.gcd(b, c)
        abc = ab * c // self.gcd(ab, c)
        left = 1
        right = n * min(a, b, c)

        while left < right:
            mid = (left + right) // 2

            count = (mid // a + mid // b + mid // c
                    - mid // ab - mid // ac - mid // bc
                    + mid // abc)

            if count >= n:
                right = mid
            else:
                left = mid + 1

        return left

    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a