class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        ws = set(wordDict)
        c = []
        r = []
        def b(i):

            if i==len(s):
                r.append(" ".join(ss))
                return
            for j in range(i,len(s)):
                w = s[i:j+1]
                if w in ws:
                    c.append(w)
                    b(j+1)
                    c.pop()
        b(0)
        return r
