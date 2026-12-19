class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        new = []
        count = 0
        for word in words:
            new.append(word)
            count += len(word)

            if count == len(s):
                return ''.join(new) == s
            if count > len(s):
                return False
        return False