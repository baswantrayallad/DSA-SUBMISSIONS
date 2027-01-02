class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda x:x[1])

        arrows=0
        last_arrows=float('-inf')
        for start,end in points:
            if start>last_arrows:
                arrows+=1
                last_arrows=end
        return arrows