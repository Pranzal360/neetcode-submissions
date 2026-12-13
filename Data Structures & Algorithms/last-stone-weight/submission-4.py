class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        for stone in range(len(stones)+1):
            stones.sort()
         #   print(stones)
            if not stones: return 0
            elif len(stones) ==1: return stones[0]
              
            x = stones[-1]
            y = stones[-2]
            if x == y :
                stones.remove(x)
                stones.remove(y)
            elif y < x :
                stones.remove(x)
                stones.remove(y)
                stones.append(x-y)
        #print(stones)
        return stones[0] if stones else 0