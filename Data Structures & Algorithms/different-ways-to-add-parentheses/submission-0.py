class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        
        def solve(expr:str)->List[int]:
            res = []
            for i,op in enumerate(expr):
                if op in "+-*":
                    left = solve(expr[:i])
                    right = solve(expr[i+1:])
                    for a in left:
                        for b in right:
                            if op =="+":
                                res.append(a+b)
                            elif op =="-":
                                res.append(a-b)
                            else:
                                res.append(a*b)
            if not res:
                res.append(int(expr))
            return res
        return solve(expression)