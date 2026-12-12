class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ascii_values = [ord(char) for char in s]
        ascii_values2 = [ord(char) for char in t]
        ascii_values.sort()
        ascii_values2.sort()

        return(ascii_values==ascii_values2)