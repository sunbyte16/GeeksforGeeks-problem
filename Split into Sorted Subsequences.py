from bisect import bisect_right

class Solution:
    def minDecreasingSub(self, arr):
        # code here
        tails = []

        for num in arr:
            idx = bisect_right(tails, num)

            if idx == len(tails):
                tails.append(num)
            else:
                tails[idx] = num

        return len(tails)
