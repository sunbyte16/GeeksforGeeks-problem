class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        # code here
        MOD = 10**9 + 7
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        window = [x % MOD for x in arr]
        product = 1

        for x in window:
            product = (product * x) % MOD

        for i in range(k, n + 1):
            nxt = product
            old = window.pop(0)
            window.append(nxt)

            product = (product * nxt) % MOD
            product = (product * pow(old, MOD - 2, MOD)) % MOD

        return window[-1]
