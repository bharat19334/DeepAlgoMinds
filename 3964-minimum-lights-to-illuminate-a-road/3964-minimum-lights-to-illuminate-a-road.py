class Solution(object):
    def minLights(self, lights):
        
        n = len(lights)
        reach = [-1]*n
        for i,v in enumerate(lights):
            if v > 0:
                l = max(0,i-v)
                r = min(n-1,i+v)
                reach[l] = max(reach[l],r)

        ans = 0
        far = -1

        for i in range(n):
            far = max(far,reach[i])

            if i > far:
                ans += 1
                far = min(n-1,i+2)

        return ans