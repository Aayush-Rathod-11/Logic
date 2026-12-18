class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allowed_set = set(allowed)
        consistent = 0

        for word in words:
            if set(word) <= allowed_set:
                consistent += 1

        return consistent