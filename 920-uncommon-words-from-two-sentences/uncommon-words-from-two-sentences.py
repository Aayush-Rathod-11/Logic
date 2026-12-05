from collections import Counter

class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        counts = Counter(s1.split())
        counts.update(s2.split())
        return [word for word, cnt in counts.items() if cnt == 1]