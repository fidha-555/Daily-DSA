class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        res = Counter(str(n))
        small = min(res.values())
        x = []
        for i in res:
            if res[i] == small:
                x.append(i)
        return int(min(x))
                
        
    
        