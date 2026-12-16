class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        size = len(s1)
        if size> len(s2):
            return False
        
        target = [0]*26
        window = [0]*26
        base = ord("a")

        for i in range(size):
            target[ord(s1[i]) - base] += 1
            window[ord(s2[i]) - base] += 1

        if window == target:
            return True

        for right in range(size, len(s2)):
            window[ord(s2[right - size]) - base] -= 1
            window[ord(s2[right]) - base] += 1

            if window == target:
                return True

        return False      