class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        for i in range(x,100):
            if i <70:
                t= t-fastRate
            else:
                t =t-slowRate
            if t < 0:
                return i
                
        return 100