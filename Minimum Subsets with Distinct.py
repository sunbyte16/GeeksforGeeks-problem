from collections import Counter

class Solution:
    def minSubsets(self, arr):
        # code here
        freq = Counter(arr)
        return max(freq.values())
