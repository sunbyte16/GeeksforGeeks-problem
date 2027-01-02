class Solution:
    def countSubarrays(self, arr, l, r):
        def count_at_most(k):
            count = 0
            length = 0

            for num in arr:
                if num <= k:
                    length += 1
                    count += length
                else:
                    length = 0

            return count

        return count_at_most(r) - count_at_most(l - 1)
