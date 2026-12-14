class Solution:
    def isPalindrome(self, s: str) -> bool:
        def is_kept(char: str) -> bool:
            return char.isascii() and char.isalnum()


        left = 0 
        right = len(s) - 1


        while left < right:
            if not is_kept(s[left]):
                left += 1
                continue
            
            if not is_kept(s[right]):
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False 

            left += 1
            right -= 1

        return True        