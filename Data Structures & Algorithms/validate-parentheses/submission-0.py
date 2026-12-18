class Solution:
    def isValid(self, s: str) -> bool:
        
        stack  = []
        opening_for = { ")": "(", "]":"[", "}": "{"}

        for char in s:
            if char not in opening_for:
                stack.append(char)
                continue
            
            if not stack or stack[-1] != opening_for[char]:
                return False

            stack.pop()

        return not stack