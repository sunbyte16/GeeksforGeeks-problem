class Solution:
    def subarrayRanges(self, arr):
        # code here
        n = len(arr)

        def sum_max():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or arr[stack[-1]] <= arr[i]):
                    j = stack.pop()
                    left = j - (stack[-1] if stack else -1)
                    right = i - j
                    total += arr[j] * left * right

                if i < n:
                    stack.append(i)

            return total

        def sum_min():
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (i == n or arr[stack[-1]] >= arr[i]):
                    j = stack.pop()
                    left = j - (stack[-1] if stack else -1)
                    right = i - j
                    total += arr[j] * left * right

                if i < n:
                    stack.append(i)

            return total

        return sum_max() - sum_min()
