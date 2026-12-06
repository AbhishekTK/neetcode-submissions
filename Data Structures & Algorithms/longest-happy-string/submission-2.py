class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        co = [a,b,c]
        r = []

        def getMax(re):
            id = -1
            mc = 0
            for i in range(3):
                if i==re or co[i]==0:
                    continue
                if mc<co[i]:
                    mc = co[i]
                    id = i
            return id
        re = -1
        while True:
            mc = getMax(re)
            if mc ==-1:
                break
            r.append(chr(mc+ord('a')))
            co[mc]-=1
            if len(r)>1 and r[-1]==res[-2]:
                re = mc
            else:
                re = -1
        return ''.join(r)