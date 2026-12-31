class Solution:
    def rotation(self, n):
        # code here
        bit = [0] * (n + 1)

        def update(i):
            while i <= n:
                bit[i] += 1
                i += i & -i

        def kth(k):
            idx = 0
            step = 1 << (n.bit_length() - 1)

            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < k:
                    idx = nxt
                    k -= bit[nxt]
                step >>= 1

            return idx + 1

        for i in range(1, n + 1):
            update(i)

        ans = [0] * n
        pos = 0

        for k in range(1, n + 1):
            remaining = n - k + 1
            pos = (pos + k) % remaining

            index = kth(pos + 1)
            ans[index - 1] = k

            update_remove = index
            while update_remove <= n:
                bit[update_remove] -= 1
                update_remove += update_remove & -update_remove

        return ans
