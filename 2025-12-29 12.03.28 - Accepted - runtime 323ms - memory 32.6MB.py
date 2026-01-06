class Solution:
    def constrainedSubsetSum(self, nums: List[int], k: int) -> int:
        from collections import deque
        
        n = len(nums)
        dp = [0] * n
        dq = deque()  # Monotonic decreasing deque storing indices
        
        for i in range(n):
            # Remove elements outside the window
            while dq and dq[0] < i - k:
                dq.popleft()
            
            # dp[i] = nums[i] + max(0, max dp[j] for j in [i-k, i-1])
            dp[i] = nums[i]
            if dq:
                dp[i] = max(dp[i], nums[i] + dp[dq[0]])
            
            # Maintain monotonic decreasing deque
            while dq and dp[dq[-1]] <= dp[i]:
                dq.pop()
            
            if dp[i] > 0:
                dq.append(i)
        
        return max(dp)