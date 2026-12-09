class Solution(object):
    def minDistance(self, word1, word2):

        if word1 == word2:
            return 0

        m = len(word1)
        n = len(word2)

        dp = [[0]*(n+1) for _ in range(m+1)]

        # LCS
        for i in range(1, m+1):
            for j in range(1, n+1):

                if word1[i-1] == word2[j-1]:
                    dp[i][j] = 1 + dp[i-1][j-1]

                else:
                    dp[i][j] = max(
                        dp[i-1][j],
                        dp[i][j-1]
                    )

        lcs = dp[m][n]

        return m + n - 2*lcs

s1 = "sea"
s2 = "eat"
obj=Solution()
print(obj.minDistance(s1,s2))