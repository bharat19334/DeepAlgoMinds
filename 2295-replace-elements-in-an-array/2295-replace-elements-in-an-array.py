class Solution(object):
    def arrayChange(self, nums, operations):

        d = {}
        for i in range(len(nums)):
            d[nums[i]] = i

        for i in range(len(operations)):
            a = operations[i][0]
            b = operations[i][1]

            index = d[a]
            nums[index] = b

            del d[a]
            d[b] = index

        return nums