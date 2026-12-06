
class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        n = len(s)

        total = [s.count('a'), s.count('b'), s.count('c')]

        if min(total) < k:
            return -1

        limit = [x - k for x in total]

        left = 0
        window = [0, 0, 0]
        max_window = 0

        for right in range(n):
            idx = ord(s[right]) - ord('a')
            window[idx] += 1

            while window[idx] > limit[idx]:
                window[ord(s[left]) - ord('a')] -= 1
                left += 1

            max_window = max(max_window, right - left + 1)

        return n - max_window
