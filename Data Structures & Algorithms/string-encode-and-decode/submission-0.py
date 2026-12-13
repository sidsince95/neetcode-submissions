class Solution:

    def encode(self, strs: List[str]) -> str:
        parts = []

        for text in strs:
            parts.extend((str(len(text)), '#', text))
        
        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []
        cursor = 0

        while cursor < len(s):
            separator = s.index('#', cursor)
            length = int(s[cursor: separator])

            start = separator + 1
            end = start + length
            result.append(s[start:end])

            cursor = end 
        return result
