class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        # use graph algoritms for this problem:
        # use a Bellman Ford like algorithm 
        # initialize a list of prices

        prices = [float("inf")] * n 
        prices[src] = 0 

        for i in range(k+1):
            tmpPrices = prices.copy()
            
            # now loop through all of the edges:
            for s, d, p in flights: #source, destination, price 
                if prices[s] == float("inf"):
                    continue 
                if prices[s] + p < tmpPrices[d]:
                    tmpPrices[d] = prices[s] + p 
            prices = tmpPrices
        
        print(prices)
        return -1 if prices[dst] == float("inf") else prices[dst]

                
        # The ultimate runtime will be O(E * K)
        # The memory usage will be O(N)