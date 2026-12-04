class Solution {
public:

    int minCostClimbingStairs(vector<int>& cost) {
        
        vector<int> dp(cost.size()); //dp table to store tabulated values        
        
        dp[0] = 0;
        dp[1] = std::min(cost[0],cost[1]);
        
        for (int i = 2; i <= cost.size() - 1; ++i) {
            dp[i] = std::min(dp[i-1] + cost[i], dp[i-2] + cost[i-1]);
        }
        return dp[dp.size() - 1];
    }
};