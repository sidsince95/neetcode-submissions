class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or len(t) > len(s):
            return ""

        deficit = {}
        for char in t:
            deficit[char] = deficit.get(char, 0) + 1

        missing = len(t)
        left = 0

        best_start = 0
        best_length = len(s)+1

        for right, char in enumerate(s):
            if char in deficit:
                if deficit[char]>0:
                    missing -=1 
                deficit[char] -=1 

            
            while missing ==0:
                length = right - left + 1
                if length < best_length:
                    best_start = left
                    best_length = length

                outgoing = s[left]
                if outgoing in deficit:
                    deficit[outgoing] += 1
                    if deficit[outgoing] >0:
                        missing +=1 
                
                left += 1
        if best_length > len(s):
            return ""

        
        return s[best_start: best_start + best_length]
        