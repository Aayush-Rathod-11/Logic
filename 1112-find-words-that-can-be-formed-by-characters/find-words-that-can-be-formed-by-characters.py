from collections import Counter

class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        base = Counter(chars)
        total = 0

        for word in words:
            w_cnt = Counter(word)
            # Every character in `word` must have at most `base[ch]` occurrences
            for ch, cnt in w_cnt.items():
                if cnt > base[ch]:
                    break
            else:
                total += len(word)

        return total