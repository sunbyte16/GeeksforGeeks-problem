class Solution:
    def decodeArray(self, presum):
    # code here
        ans = [presum[0]]

        for i in range(1, len(presum)):
            ans.append(presum[i] - presum[i - 1])

        return ans
