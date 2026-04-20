def solve_lcs(s1, s2):
    """
    Longest Common Subsequence using bottom-up tabulation.
    Returns: lcs_string, dp_table (as 2D list), length
    """
    m = len(s1)
    n = len(s2)

    # Build DP table: (m+1) x (n+1)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Backtrack to reconstruct the LCS string
    lcs_chars = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs_chars.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_chars.reverse()
    lcs_string = ''.join(lcs_chars)
    lcs_length = dp[m][n]

    return lcs_string, lcs_length, dp
