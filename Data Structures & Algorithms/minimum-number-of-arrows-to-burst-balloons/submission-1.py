class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda x: x[1])

        arrows = 0
        last_arrow = float('-inf')

        for start, end in points:
            if start > last_arrow:
                arrows += 1
                last_arrow = end

        return arrows