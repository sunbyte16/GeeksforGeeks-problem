class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        # code here
        d = r - l

        # Check whether a valid bitonic sequence is possible
        if n > 2 * d + 1:
            return [-1]

        # Minimum number of increasing steps required
        k = max(1, n - 1 - d)

        # Build increasing part up to the peak
        ans = list(range(r - k, r + 1))

        # Build strictly decreasing part
        ans.extend(range(r - 1, r - (n - k - 1) - 1, -1))

        return ans
