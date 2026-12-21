class Solution(object):
    def possiblyEquals(self, s1, s2):

        n=len(s1)
        m=len(s2)
        memo={}
        def dfs(i,j,d):
            if (i,j,d) in memo:
                return memo[(i,j,d)]

            if i==n and j==m:
                return d==0

            memo[(i,j,d)]=False
            if i<n and s1[i].isdigit():
                num=0
                for k in range(i,min(i+3,n)):
                    if not s1[k].isdigit():
                        break
                    num=num*10+int(s1[k])
                    if dfs(k+1,j,d+num):
                        memo[(i,j,d)]=True
                        return True

            if j<m and s2[j].isdigit():
                num=0
                for k in range(j,min(j+3,m)):
                    if not s2[k].isdigit():
                        break
                    num=num*10+int(s2[k])
                    if dfs(i,k+1,d-num):
                        memo[(i,j,d)]=True
                        return True

            if d>0 and j<m and s2[j].isalpha():
                if dfs(i,j+1,d-1):
                    memo[(i,j,d)]=True
                    return True

            if d<0 and i<n and s1[i].isalpha():
                if dfs(i+1,j,d+1):
                    memo[(i,j,d)]=True
                    return True

            if d==0 and i<n and j<m:
                if s1[i].isalpha() and s2[j].isalpha() and s1[i]==s2[j]:
                    if dfs(i+1,j+1,0):
                        memo[(i,j,d)]=True
                        return True

            return False

        return dfs(0,0,0)