class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        
        mp ={}
        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        n=len(s)
        m=len(sub)
        for i in range(n-m+1):
            j = 0
            while j<m:
                if s[i+j] == sub[j] or s[i+j] in mp.get(sub[j],set()):
                    j += 1
                else:
                    break

            if j==m:
                return True

        return False
        