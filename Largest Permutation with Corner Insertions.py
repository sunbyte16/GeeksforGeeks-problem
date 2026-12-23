from collections import deque

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        # code here
        result = deque()

        for x in arr:
            if not result or x >= result[0]:
                result.appendleft(x)
            else:
                result.append(x)

        return list(result)
