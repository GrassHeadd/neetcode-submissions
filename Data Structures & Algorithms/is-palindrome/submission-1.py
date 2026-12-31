class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_char = list(s)
        start = 0
        end = len(s) - 1 
        while start < end:
            if not s_char[start].isalnum():
                start += 1
                continue
            if not s_char[end].isalnum():
                end -= 1
                continue
            if s_char[start].lower() != s_char[end].lower():
                return False 
            start += 1
            end -= 1
            
        return True
        