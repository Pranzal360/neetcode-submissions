class Solution:
    def isPalindrome(self, s: str) -> bool:
        s= ''.join(char for char in s if char.isalnum()).lower()
        rev = s[::-1]
        return rev==s