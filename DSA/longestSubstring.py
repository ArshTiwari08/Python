class Solution:
    def longestKSubstr(self, s, k):

        n = len(s)
        low = 0
        freq = {}
        max_len = -1
        for i in range(n):
            freq[s[i]] = freq.get(s[i], 0) + 1
            while len(freq) > k:
                freq[s[low]] -= 1
                if freq[s[low]] == 0:
                    del freq[s[low]]
                low += 1
            if len(freq) == k:
                max_len = max(max_len, i - low + 1)
        return max_len

obj = Solution()
s = "aabacbebebe"
k = 3

print(obj.longestKSubstr(s,k))

