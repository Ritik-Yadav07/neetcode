class Solution:
    def scoreOfString(self, s: str) -> int:
        score = 0

        for i in range(len(s) - 1):
            pair = abs(ord(s[i]) - ord(s[i+1]))
            score += pair
        
        return score