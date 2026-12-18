class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        m = len(text1)
        n = len(text2)

        # Initialize a 2D memoization table.
        # -1 means the subproblem has not been calculated.
        dp = [[-1] * n for _ in range(m)]

        def LCS(i, j):

            # Base case: one of the strings has been exhausted.
            if i == m or j == n:
                return 0

            # If already calculated, reuse the result.
            if dp[i][j] != -1:
                return dp[i][j]

            # Case 1: the two characters match.
            # Count this character and move both indices forward.
            if text1[i] == text2[j]:
                dp[i][j] = 1 + LCS(i + 1, j + 1)

            # Case 2: the two characters do not match.
            # Skip one character from either string.
            else:
                dp[i][j] = max(LCS(i + 1, j),
                               LCS(i, j + 1))

            return dp[i][j]

        # Start from the beginning of both strings.
        return LCS(0, 0)
        