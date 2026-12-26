class Solution:
    def minDeques(self, arr):
        # code here 
        n = len(arr)

        # Position of each element in sorted order
        order = sorted(range(n), key=lambda i: arr[i])
        pos = [0] * n

        for rank, idx in enumerate(order):
            pos[rank] = idx

        # Find next smaller position to the right
        next_smaller = [n] * n
        stack = []

        for i in range(n - 1, -1, -1):
            while stack and pos[stack[-1]] > pos[i]:
                stack.pop()

            next_smaller[i] = stack[-1] if stack else n
            stack.append(i)

        # Greedily form the largest valid sorted-value ranges
        count = 0
        left = 0

        while left < n:
            right = n - 1
            min_pos = pos[left]

            j = left + 1
            while j <= right:
                if pos[j] < min_pos:
                    min_pos = pos[j]
                else:
                    right = min(right, next_smaller[j] - 1)

                j += 1

            count += 1
            left = right + 1

        return count
