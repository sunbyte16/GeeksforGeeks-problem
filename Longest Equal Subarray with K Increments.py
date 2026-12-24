from collections import deque

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        # code here
        dq = deque()
        left = 0
        total = 0
        ans = 0

        for right in range(len(arr)):
            total += arr[right]

            while dq and arr[dq[-1]] <= arr[right]:
                dq.pop()
            dq.append(right)

            while arr[dq[0]] * (right - left + 1) - total > k:
                if dq[0] == left:
                    dq.popleft()

                total -= arr[left]
                left += 1

            ans = max(ans, right - left + 1)

        return ans
