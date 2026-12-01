class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        s = set(allowed)
        r = 0
        for w in words:
            for c in w:
                if c not in s:
                    r -= 1
                    break
            r += 1

        return r