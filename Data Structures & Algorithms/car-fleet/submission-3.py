from typing import List


class Solution:

  def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
    cars= sorted(zip(position,speed),reverse=True)
    slowestSpeed = 0.0
    fleet=0
    for pos,sped in cars: 
      timeTaken = (target-pos)/sped
      if timeTaken > slowestSpeed:
        fleet+=1;
        slowestSpeed = timeTaken
    return fleet