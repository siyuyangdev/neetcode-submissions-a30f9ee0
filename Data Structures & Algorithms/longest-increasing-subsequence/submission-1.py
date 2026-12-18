class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        n = len(nums)

        if n == 0:
            return 0

        # dp[i] = length of the longest increasing
        # subsequence ending at index i.
        dp = [1] * n

        # Process each element from left to right.
        for i in range(1, n):

            # Examine all previous elements.
            for j in range(i):

                # Check whether nums[i] can extend
                # the increasing subsequence ending at j.
                if nums[j] < nums[i]:

                    # Choose the longer subsequence.
                    dp[i] = max(dp[i], dp[j] + 1)

        # Return the longest increasing subsequence length.
        return max(dp)
        