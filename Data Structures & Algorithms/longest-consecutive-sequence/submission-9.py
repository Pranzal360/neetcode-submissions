class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        

        numSet = set(nums)
        
        longest=1;
        if (len(nums)==0):
            return 0
        for num in numSet:
          # check left
          if num -1 not in numSet and num+1 in numSet:
              length=0;
              while (num+length) in numSet:
                length+=1;
              if length > longest:
                longest = length
            # if exists, it is ` seq escape
        return longest

