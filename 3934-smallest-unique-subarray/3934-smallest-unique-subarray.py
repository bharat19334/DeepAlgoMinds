class Solution(object):
    def smallestUniqueSubarray(self, nums):

        n = len(nums)
        names = [nums]
        for h in [1 << k for k in range(n.bit_length() - 1)]:
            d = {}
            b = names[-1]
            names.append([d.setdefault((a, c), len(d)) for a, c in zip(b, b[h:])])

        def check(length):
            k = length.bit_length() - 1
            b = names[k]
            return 1 in Counter(zip(b, b[length - (1 << k):])).values()

        l, r = 1, n
        while l < r:
            m = (l + r) // 2
            if check(m):
                r = m
            else:
                l = m + 1

        return l
        