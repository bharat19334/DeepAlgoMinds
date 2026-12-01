class Solution(object):
    def friendRequests(self, n, restrictions, requests):
       
        parent = list(range(n))
        result = []
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        for u, v in requests:
            a = find(u)
            b = find(v)

            if a == b:
                result.append(True)
                continue

            valid = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == a and ry == b) or (rx == b and ry == a):
                    valid = False
                    break

            if valid:
                parent[a] = b
                result.append(True)
            else:
                result.append(False)

        return result