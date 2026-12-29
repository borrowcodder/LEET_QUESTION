class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        result=list(s.split())
        return len(result[-1])